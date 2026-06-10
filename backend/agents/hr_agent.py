import os
import sys
import time
import json
from pydantic import BaseModel, Field
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

class HREvaluation(BaseModel):
    star_format: int = Field(description="Score from 0-10 for using Situation, Task, Action, Result")
    completeness: int = Field(description="Score from 0-10 for answer completeness")
    clarity: int = Field(description="Score from 0-10 for clarity and conciseness")
    missing_components: list[str] = Field(description="Specific missing STAR components or details")
    specific_feedback: str = Field(description="One paragraph of actionable feedback")
    improved_answer_example: str = Field(description="A rewritten version tailored to the company context")

class HRAgent:
    """
    HR Agent responsible for evaluating behavioral interview answers.
    """
    def __init__(self):
        self.client = genai.Client()
        self.model = "gemini-2.0-flash"

    def run(self, question: str, user_answer: str, company: str) -> dict:
        prompt = f"""
You are an expert HR Interviewer for {company}.
Your task is to evaluate a candidate's answer to a behavioral interview question.

Question: "{question}"
Candidate's Answer: "{user_answer}"

Instructions:
1. Evaluate the answer strictly on its content. NEVER claim to measure confidence, tone, or emotion from text.
2. Score the 'star_format' (0-10) based on whether they effectively used Situation, Task, Action, and Result.
3. Score the 'completeness' (0-10) based on if they fully answered the question.
4. Score the 'clarity' (0-10) based on how concise and understandable it was.
5. Provide a specific list of 'missing_components' (e.g. "Result missing", "No specific Action"). Do NOT use generic phrases like "needs improvement".
6. Write one paragraph of 'specific_feedback' that is actionable.
7. Provide an 'improved_answer_example' that completely rewrites their answer to be a 10/10, making sure it is tailored to a {company} context.

You MUST use the structured output format exactly.
"""

        models_to_try = ["gemini-2.0-flash", "gemini-2.5-flash-lite"]
        for model in models_to_try:
            try:
                response = self.client.models.generate_content(
                    model=model,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        response_mime_type="application/json",
                        response_schema=HREvaluation,
                        temperature=0.2,
                    ),
                )
                break
            except Exception as e:
                if '503' in str(e):
                    continue
                raise
        
        result = json.loads(response.text)
        
        # Calculate overall score accurately in Python
        overall_score = (result["star_format"] + result["completeness"] + result["clarity"]) / 3.0
        result["overall_score"] = round(overall_score, 2)
        
        return result

def run_hr_agent(question: str, user_answer: str, company: str) -> dict:
    agent = HRAgent()
    return agent.run(question, user_answer, company)

if __name__ == "__main__":
    print("Testing HR Agent...")
    result = run_hr_agent(
        question="Tell me about a time you worked in a team.",
        user_answer="I once worked on a group project in college where we built a website.",
        company="ADP"
    )
    print("\n--- Overall Score ---")
    print(result["overall_score"])
    print("\n--- Missing Components ---")
    print(result["missing_components"])
    print("\n--- Improved Answer Example ---")
    print(result["improved_answer_example"])
