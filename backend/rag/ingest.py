import os
import json
import glob
from google import genai
import chromadb
from dotenv import load_dotenv

load_dotenv()

# Initialize Gemini Client
client = genai.Client()

# Initialize ChromaDB (persistent)
default_db_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "chroma_db"))
CHROMA_PATH = os.getenv('CHROMA_PATH', default_db_path)
chroma_client = chromadb.PersistentClient(path=CHROMA_PATH)

# Collections
company_info_collection = chroma_client.get_or_create_collection(name="company_info")
interview_experiences_collection = chroma_client.get_or_create_collection(name="interview_experiences")
dsa_topics_collection = chroma_client.get_or_create_collection(name="dsa_topics")

def get_embedding(text: str):
    response = client.models.embed_content(
        model="gemini-embedding-2",
        contents=text
    )
    return response.embeddings[0].values

def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 100):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks

def ingest_company_data(filepath: str):
    if not os.path.exists(filepath):
        print(f"File not found: {filepath}")
        return
    
    with open(filepath, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    for idx, item in enumerate(data):
        company = item.get("company", "Unknown")
        role = item.get("role", "Unknown")
        difficulty = item.get("difficulty_level", "Unknown")
        topics_list = item.get("topics", [])
        topic_names = [t.get("topic") for t in topics_list if "topic" in t]
        topic_str = ", ".join(topic_names)
        
        # Ingest into company_info
        content = json.dumps(item)
        chunks = chunk_text(content)
        for chunk_idx, chunk in enumerate(chunks):
            embedding = get_embedding(chunk)
            metadata = {
                "company": company,
                "role": role,
                "topic": topic_str,
                "difficulty": difficulty,
                "source": filepath
            }
            doc_id = f"company_{idx}_chunk_{chunk_idx}"
            
            company_info_collection.add(
                ids=[doc_id],
                embeddings=[embedding],
                metadatas=[metadata],
                documents=[chunk]
            )
            print(f"Ingested company info: {doc_id}")
            
        # Ingest into dsa_topics
        for t_idx, t in enumerate(topics_list):
            topic_name = t.get("topic", "General")
            t_content = json.dumps(t)
            t_embedding = get_embedding(t_content)
            t_metadata = {
                "company": company,
                "role": role,
                "topic": topic_name,
                "difficulty": t.get("difficulty", "Unknown"),
                "source": filepath
            }
            t_doc_id = f"dsatopic_{company}_{idx}_{t_idx}"
            
            dsa_topics_collection.add(
                ids=[t_doc_id],
                embeddings=[t_embedding],
                metadatas=[t_metadata],
                documents=[t_content]
            )
            print(f"Ingested DSA topic: {t_doc_id}")

def ingest_interview_experiences(directory: str):
    if not os.path.exists(directory):
        print(f"Directory not found: {directory}")
        return

    # Assume text or markdown files in the directory
    files = glob.glob(os.path.join(directory, "**/*.*"), recursive=True)
    for filepath in files:
        if not os.path.isfile(filepath):
            continue
            
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            
        filename = os.path.basename(filepath)
        company = "Unknown"
        role = "Unknown"
        topic = "General"
        difficulty = "Unknown"
        
        # Example parsing: "Google_SWE_Arrays_Hard.txt"
        parts = filename.replace('.txt', '').replace('.md', '').split('_')
        if len(parts) >= 4:
            company = parts[0]
            role = parts[1]
            # Replace hyphens with spaces for role (e.g. SDE-Intern -> SDE Intern)
            role = role.replace('-', ' ')
            topic = parts[2]
            difficulty = parts[3]
        
        chunks = chunk_text(content)
        for chunk_idx, chunk in enumerate(chunks):
            embedding = get_embedding(chunk)
            metadata = {
                "company": company,
                "role": role,
                "topic": topic,
                "difficulty": difficulty,
                "source": filepath
            }
            doc_id = f"exp_{filename}_chunk_{chunk_idx}"
            
            interview_experiences_collection.add(
                ids=[doc_id],
                embeddings=[embedding],
                metadatas=[metadata],
                documents=[chunk]
            )
            print(f"Ingested interview experience: {doc_id}")

if __name__ == "__main__":
    # Define data paths
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "data"))
    company_data_path = os.path.join(base_dir, "company_data.json")
    interview_exp_dir = os.path.join(base_dir, "interview_experiences")
    
    print("Starting ingestion process...")
    ingest_company_data(company_data_path)
    ingest_interview_experiences(interview_exp_dir)
    print("Ingestion complete.")
