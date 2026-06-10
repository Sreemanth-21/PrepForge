import os
import sys
import logging
from datetime import datetime
from dotenv import load_dotenv

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from agents.company_agent import run_company_agent
from agents.technical_agent import run_technical_agent
from agents.hr_agent import run_hr_agent
from agents.feedback_agent import run_feedback_agent

load_dotenv()

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def run_full_pipeline(company: str, role: str, experience_level: str, hr_question: str = None, hr_answer: str = None) -> dict:
    """
    Root Orchestrator agent that manages the pipeline execution.
    """
    company_data = None
    technical_data = None
    hr_data = None
    feedback_data = None
    session_saved = False

    # 1. Run CompanyAgent
    try:
        logger.info("Running CompanyAgent...")
        company_data = run_company_agent(company, role)
    except Exception as e:
        logger.error(f"CompanyAgent failed: {e}")

    # 2. Run TechnicalAgent
    try:
        logger.info("Running TechnicalAgent...")
        technical_data = run_technical_agent(company, role, experience_level)
    except Exception as e:
        logger.error(f"TechnicalAgent failed: {e}")

    # 3. Run HRAgent
    if hr_question and hr_answer:
        try:
            logger.info("Running HRAgent...")
            hr_data = run_hr_agent(hr_question, hr_answer, company)
        except Exception as e:
            logger.error(f"HRAgent failed: {e}")

    # 4. Run FeedbackAgent
    try:
        logger.info("Running FeedbackAgent...")
        feedback_data = run_feedback_agent(
            company_data=company_data if company_data else {},
            technical_data=technical_data if technical_data else {"prep_priority": [], "weak_areas": [], "topic_heatmap": {}},
            hr_data=hr_data
        )
    except Exception as e:
        logger.error(f"FeedbackAgent failed: {e}")

    # 5. Save session to MongoDB
    try:
        import pymongo
        mongo_uri = os.getenv("MONGODB_URI")
        if mongo_uri:
            client = pymongo.MongoClient(mongo_uri, serverSelectionTimeoutMS=2000)
            db = client.get_database("prepforge")
            sessions = db.get_collection("sessions")
            
            weak_areas = technical_data.get("weak_areas", []) if technical_data else []
            readiness_score = feedback_data.get("readiness_score", 0) if feedback_data else 0
            
            doc = {
                "user_id": "default_user",
                "company": company,
                "role": role,
                "weak_areas": weak_areas,
                "roadmap_generated": datetime.utcnow().isoformat(),
                "overall_readiness": readiness_score
            }
            sessions.insert_one(doc)
            session_saved = True
            logger.info("Session saved to MongoDB.")
        else:
            logger.warning("MONGODB_URI not found in .env, skipping DB save.")
    except Exception as e:
        logger.error(f"Failed to save session to MongoDB: {e}")

    # 6. Return compiled final report
    return {
        "company_analysis": company_data,
        "technical_analysis": technical_data,
        "hr_evaluation": hr_data,
        "preparation_roadmap": feedback_data,
        "session_saved": session_saved
    }
