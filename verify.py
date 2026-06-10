import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), "backend"))

from rag.retriever import get_context_and_heatmap

companies = [
  ("Google", "SDE Intern"),
  ("Amazon", "SDE Intern"),
  ("Flipkart", "SDE Intern"),
  ("Infosys", "SDE Fresher"),
  ("Microsoft", "Data Analyst Intern")
]

for company, role in companies:
  result = get_context_and_heatmap(query=f"interview experiences for {company}", company=company, role=role, top_k=10, collection_name="dsa_topics")
  print(f"{company} - {role}:")
  print(result["heatmap_data"])
  print("---")
