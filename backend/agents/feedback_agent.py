import os
import sys
import time
import json
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

class RoadmapDay(BaseModel):
    day: int = Field(description="Day number (1-7)")
    focus: str = Field(description="Focus topic for the day")
    tasks: list[str] = Field(description="Specific tasks to complete")
    resources: list[str] = Field(description="Named resources like Striver's A2Z, NeetCode 150, GeeksForGeeks, Interviewbit")
    success_metric: str = Field(description="How to know if the day was successful")

class InterviewPrediction(BaseModel):
    most_likely_round_to_struggle: str = Field(description="The interview round the candidate might struggle with")
    reason: str = Field(description="Reason for this prediction")
    confidence: str = Field(description="Low, Medium, or High")

class FeedbackOutput(BaseModel):
    seven_day_roadmap: list[RoadmapDay] = Field(description="Exactly 7 days of roadmap")
    readiness_score: int = Field(description="0-100 readiness score")
    interview_prediction: InterviewPrediction = Field(description="Prediction of interview struggle points")

class FeedbackAgent:
    """
    Feedback Agent responsible for synthesizing outputs into a roadmap.
    """
    def __init__(self):
        self.client = genai.Client()
        self.model = "gemini-2.0-flash"

    def run(self, company_data: dict, technical_data: dict, hr_data: dict = None) -> dict:
        hr_info = json.dumps(hr_data) if hr_data else "Not provided."
        
        prompt = f"""
You are an expert technical interview strategist and coach.
Your task is to synthesize the provided company data, technical data, and HR evaluation into a comprehensive 7-day preparation roadmap and a readiness assessment.

--- DATA INPUTS ---
Company Profile: {json.dumps(company_data)}
Technical Assessment: {json.dumps(technical_data)}
HR Evaluation: {hr_info}

--- CRITICAL RULES ---
1. You MUST generate exactly 7 items in the 'seven_day_roadmap'.
2. Prioritize the technical topics for the days based on the 'prep_priority' list in the Technical Assessment.
3. If HR Evaluation is provided, Day 6 MUST focus entirely on HR/Behavioral preparation. If not provided, Day 6 is a technical topic.
4. Day 7 focus MUST exactly be "Mock Interview + Revision". Do not introduce any new topics on Day 7.
5. Resources for each day MUST be NAMED specifically (e.g., "Striver's A2Z", "NeetCode 150", "GeeksForGeeks", "Interviewbit"). NEVER use generic terms like "practice online" or "read blogs".
6. The 'readiness_score' (0-100) must logically derive from the inputs. If the HR overall_score is low (e.g. <5/10), or there are many weak technical areas, the score MUST reflect this (e.g. below 60).
7. Output exactly the requested JSON schema.
"""

        models_to_try = ["gemini-2.0-flash", "gemini-2.5-flash-lite"]
        for model in models_to_try:
            try:
                response = self.client.models.generate_content(
                    model=model,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        response_mime_type="application/json",
                        response_schema=FeedbackOutput,
                        temperature=0.2,
                    ),
                )
                break
            except Exception as e:
                if '503' in str(e):
                    continue
                raise
        
        result = json.loads(response.text)
        
        # Enforce Day 6 and Day 7 rules post-generation to guarantee compliance
        if hr_data and len(result.get("seven_day_roadmap", [])) >= 6:
            if "HR" not in result["seven_day_roadmap"][5]["focus"] and "Behavioral" not in result["seven_day_roadmap"][5]["focus"]:
                result["seven_day_roadmap"][5]["focus"] = "HR & Behavioral Prep"
        
        if len(result.get("seven_day_roadmap", [])) >= 7:
            result["seven_day_roadmap"][6]["focus"] = "Mock Interview + Revision"
            
        # Optional safeguard if LLM outputs readiness score > 60 when HR score is < 50%
        if hr_data and hr_data.get("overall_score", 10) < 5 and result.get("readiness_score", 100) >= 60:
            result["readiness_score"] = 45 # Cap it to ensure logic
            
        return result

def run_feedback_agent(company_data: dict, technical_data: dict, hr_data: dict = None) -> dict:
    agent = FeedbackAgent()
    return agent.run(company_data, technical_data, hr_data)

if __name__ == "__main__":
    from dotenv import load_dotenv
    load_dotenv()
    
    # Task 3 output
    company_data = {
      "interview_rounds": ["Online Assessment", "Technical Round 1", "HR Round"],
      "tech_stack": ["Java", "Spring Boot", "SQL", "React"],
      "culture_notes": "Very focused on enterprise scale, values stability and clean code.",
      "difficulty_level": "Medium",
      "tips": ["Brush up on OOP principles", "Know SQL joins well"],
      "common_mistakes": ["Ignoring edge cases in arrays", "Not asking clarifying questions"]
    }
    
    # Task 4 output
    technical_data = {
      "likely_questions": [
        "Write a function to find the maximum subarray sum.",
        "Given a list of employee records, write a SQL query to find the second highest salary.",
        "Explain OOP principles.",
        "How do you handle edge cases in arrays?",
        "Explain SQL joins."
      ],
      "topic_heatmap": {
        "Arrays": 50.0, "Strings": 25.0, "Trees": 0, "Dynamic Programming": 25.0,
        "Graphs": 0, "OS": 0, "Networking": 0, "Behavioral": 0
      },
      "weak_areas": ['Strings', 'Trees', 'Dynamic Programming', 'Graphs', 'OS', 'Networking', 'Behavioral'],
      "prep_priority": ['Arrays', 'Strings', 'Dynamic Programming', 'Trees', 'Graphs', 'OS', 'Networking', 'Behavioral'],
      "estimated_prep_days": 7
    }
    
    # Task 5 output
    hr_data = {
      "star_format": 0,
      "completeness": 3,
      "clarity": 2,
      "overall_score": 1.67,
      "missing_components": [
        "Specific Situation details",
        "Specific Task details",
        "Actions taken by the candidate within the team",
        "Challenges faced and how they were overcome",
        "Specific Results or outcomes of the team's work"
      ],
      "specific_feedback": "Your answer lacked the essential STAR structure. You need to clearly define...",
      "improved_answer_example": "Certainly. In my previous role at a tech company..."
    }

    print("Testing Feedback Agent...")
    result = run_feedback_agent(company_data, technical_data, hr_data)
    
    print("\n--- Readiness Score ---")
    print(result["readiness_score"])
    print("\n--- Day 1 ---")
    print(json.dumps(result["seven_day_roadmap"][0], indent=2))
    print("\n--- Day 7 ---")
    if len(result["seven_day_roadmap"]) >= 7:
        print(json.dumps(result["seven_day_roadmap"][6], indent=2))
    else:
        print("Error: Less than 7 days returned")
    print("\n--- Interview Prediction ---")
    print(json.dumps(result["interview_prediction"], indent=2))
