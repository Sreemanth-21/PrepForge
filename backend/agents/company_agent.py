import os
import sys
import time
import json
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

# Add backend directory to sys.path to allow importing from rag
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from rag.retriever import get_context_and_heatmap

class CompanyInterviewInfo(BaseModel):
    interview_rounds: list[str] = Field(description="List of interview round names")
    tech_stack: list[str] = Field(description="List of technologies used at the company")
    culture_notes: str = Field(description="Summary of the company culture")
    difficulty_level: str = Field(description="Difficulty level: Easy, Medium, or Hard")
    tips: list[str] = Field(description="Preparation tips for the interview")
    common_mistakes: list[str] = Field(description="Common mistakes candidates make")

class CompanyAgent:
    """
    Company Agent responsible for researching company-specific interview info.
    """
    def __init__(self):
        self.client = genai.Client()
        self.model = "gemini-2.0-flash"

    def run(self, company: str, role: str) -> dict:
        """
        Executes the agent logic to fetch context and generate structured output.
        """
        # Query ChromaDB using the retriever
        query_str = f"Interview structure, tech stack, culture, difficulty, tips, and common mistakes for {role} at {company}"
        retrieval = get_context_and_heatmap(
            query=query_str,
            company=company,
            role=role,
            top_k=5,
            collection_name="company_info"
        )
        
        context_texts = [chunk["document"] for chunk in retrieval.get("retrieved_chunks", [])]
        context_str = "\n".join(context_texts) if context_texts else "No context found in ChromaDB."

        prompt = f"""
You are an expert technical recruiter and interview preparation assistant.
Your task is to compile a structured profile for an interview at a specific company and role.

Company: {company}
Role: {role}

Instructions:
1. Use the provided "Context from Knowledge Base" (retrieved from ChromaDB) to fill in the required fields.
2. If the context is missing certain details, use your extensive internal knowledge (Gemini grounding) to accurately fill in the remaining fields.
3. Your output MUST match the requested JSON schema exactly. No fields can be missing or null.
4. "difficulty_level" should be one of "Easy", "Medium", or "Hard" (or a combination if justified, e.g. "Medium-Hard").

Context from Knowledge Base:
---
{context_str}
---
"""

        # Generate structured content using Gemini
        models_to_try = ["gemini-2.0-flash", "gemini-2.5-flash-lite"]
        for model in models_to_try:
            try:
                response = self.client.models.generate_content(
                    model=model,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        response_mime_type="application/json",
                        response_schema=CompanyInterviewInfo,
                        temperature=0.2,
                    ),
                )
                break
            except Exception as e:
                if '503' in str(e):
                    continue
                raise
        
        return json.loads(response.text)

def run_company_agent(company: str, role: str) -> dict:
    agent = CompanyAgent()
    return agent.run(company, role)

if __name__ == "__main__":
    result = run_company_agent("ADP", "SDE Intern")
    print(json.dumps(result, indent=2))
