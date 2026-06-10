import os
import sys
import time
import json
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from rag.retriever import get_context_and_heatmap, calculate_topic_frequencies

class TechnicalInterviewInfo(BaseModel):
    likely_questions: list[str] = Field(description="Top 10 probable interview questions")
    estimated_prep_days: int = Field(description="Estimated days needed for preparation")

class TechnicalAgent:
    def __init__(self):
        self.client = genai.Client()
        self.model = "gemini-2.0-flash"

    def run(self, company: str, role: str, experience_level: str) -> dict:
        # 1. Experience Level Query Logic (Influences query filter)
        if experience_level.lower() == "fresher":
            query = f"fundamental interview questions, easy topics, array and string basics for {role} at {company}"
        elif "1" in experience_level or "2" in experience_level:
            query = f"intermediate interview questions, medium topics, trees, graphs, dynamic programming for {role} at {company}"
        else:
            query = f"advanced interview questions, system design, hard topics, architecture, leadership for {role} at {company}"
            
        # 2. Retrieve from both collections
        exp_res = get_context_and_heatmap(query, company=company, role=role, top_k=5, collection_name="interview_experiences")
        dsa_res = get_context_and_heatmap(query, company=company, role=role, top_k=5, collection_name="dsa_topics")
        
        combined_chunks = exp_res.get("retrieved_chunks", []) + dsa_res.get("retrieved_chunks", [])
        
        # 3. Calculate Topic Frequencies strictly from retrieval
        true_heatmap = calculate_topic_frequencies(combined_chunks)
        
        # Base schema keys required by the spec
        final_heatmap = {
            "Arrays": 0, "Strings": 0, "Trees": 0, "Dynamic Programming": 0,
            "Graphs": 0, "OS": 0, "Networking": 0, "Behavioral": 0
        }
        
        # Merge actual retrieved topics into the final heatmap
        for k, v in true_heatmap.items():
            final_heatmap[k] = v
            
        # 4. Calculate weak areas and prep priority automatically (CRITICAL RULE)
        weak_areas = [k for k, v in final_heatmap.items() if v < 50]
        prep_priority = sorted(final_heatmap.keys(), key=lambda k: final_heatmap[k], reverse=True)
        
        # Build context string
        context_texts = [chunk["document"] for chunk in combined_chunks]
        context_str = "\n".join(context_texts) if context_texts else "No specific context found."

        prompt = f"""
You are an expert technical interviewer and coach.
Your task is to generate a structured preparation guide based ONLY on the provided context and instructions.

Company: {company}
Role: {role}
Experience Level: {experience_level}

Context from Knowledge Base:
---
{context_str}
---

Instructions:
1. Extract the top 10 probable interview questions for "likely_questions" based on the context.
2. Estimate the number of days needed for preparation ("estimated_prep_days").
"""

        models_to_try = ["gemini-2.0-flash", "gemini-2.5-flash-lite"]
        for model in models_to_try:
            try:
                response = self.client.models.generate_content(
                    model=model,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        response_mime_type="application/json",
                        response_schema=TechnicalInterviewInfo,
                        temperature=0.2,
                    ),
                )
                break
            except Exception as e:
                if '503' in str(e):
                    continue
                raise
        
        result = json.loads(response.text)
        
        # 5. Overwrite critical rules to GUARANTEE compliance
        result["topic_heatmap"] = final_heatmap
        result["weak_areas"] = weak_areas
        result["prep_priority"] = prep_priority
        
        return result

def run_technical_agent(company: str, role: str, experience_level: str) -> dict:
    agent = TechnicalAgent()
    return agent.run(company, role, experience_level)

if __name__ == "__main__":
    result = run_technical_agent("ADP", "SDE Intern", "Fresher")
    print(result["topic_heatmap"])
    print(result["weak_areas"])
    print(result["prep_priority"])
