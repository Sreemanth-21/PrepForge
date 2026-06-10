import os
from typing import Optional, List
from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, model_validator
import pymongo
from google import genai
import chromadb

from agents.root_agent import run_full_pipeline
from agents.hr_agent import run_hr_agent

router = APIRouter()

# Pydantic models for requests
class AnalyzeRequest(BaseModel):
    company: str
    role: str
    experience_level: str
    hr_question: Optional[str] = None
    hr_answer: Optional[str] = None

    @model_validator(mode='after')
    def check_hr_fields(self):
        # Both must be present or neither
        if bool(self.hr_question) != bool(self.hr_answer):
            raise ValueError('Both hr_question and hr_answer must be provided together, or neither.')
        return self

class HREvaluateRequest(BaseModel):
    question: str
    user_answer: str
    company: str

@router.post("/analyze")
async def analyze_pipeline(req: AnalyzeRequest):
    """
    Runs the full multi-agent pipeline.
    WARNING: This endpoint triggers 5 agents and may be slow (expect 15-30s latency).
    """
    try:
        result = run_full_pipeline(
            company=req.company,
            role=req.role,
            experience_level=req.experience_level,
            hr_question=req.hr_question,
            hr_answer=req.hr_answer
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@router.post("/hr/evaluate")
async def hr_evaluate(req: HREvaluateRequest):
    try:
        result = run_hr_agent(req.question, req.user_answer, req.company)
        return result
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@router.get("/sessions/{user_id}")
async def get_sessions(user_id: str):
    mongo_uri = os.getenv("MONGODB_URI")
    if not mongo_uri:
        return []
    
    try:
        client = pymongo.MongoClient(mongo_uri, serverSelectionTimeoutMS=2000)
        db = client.get_database("prepforge")
        sessions = db.get_collection("sessions")
        # Find sessions and sort by roadmap_generated descending
        cursor = sessions.find({"user_id": user_id}, {"_id": 0}).sort("roadmap_generated", pymongo.DESCENDING)
        return list(cursor)
    except Exception:
        # If MongoDB not connected: return empty list (no crash)
        return []

@router.get("/health")
async def health_check():
    health_status = {"chromadb": "error", "gemini": "error"}
    
    # 1. Check ChromaDB
    try:
        default_chroma_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "chroma_db"))
        CHROMA_PATH = os.getenv('CHROMA_PATH', default_chroma_path)
        chroma_client = chromadb.PersistentClient(path=CHROMA_PATH)
        chroma_client.heartbeat()
        health_status["chromadb"] = "ok"
    except Exception:
        pass

    # 2. Check Gemini API
    try:
        genai_client = genai.Client()
        # Ping the API
        genai_client.models.get(model='gemini-2.5-flash')
        health_status["gemini"] = "ok"
    except Exception:
        pass

    overall_status = "healthy" if all(v == "ok" for v in health_status.values()) else "degraded"
    return {
        "chromadb": health_status["chromadb"],
        "gemini": health_status["gemini"],
        "status": overall_status
    }
