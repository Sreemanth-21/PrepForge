import os
from collections import Counter
from typing import List, Dict, Any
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

def get_embedding(text: str) -> List[float]:
    response = client.models.embed_content(
        model="gemini-embedding-2",
        contents=text
    )
    return response.embeddings[0].values

def retrieve_chunks(
    query: str, 
    collection_name: str,
    company: str = None, 
    role: str = None, 
    top_k: int = 20
) -> List[Dict[str, Any]]:
    """
    Retrieve top-k chunks from ChromaDB with optional company and role filters.
    """
    try:
        collection = chroma_client.get_collection(name=collection_name)
    except Exception as e:
        print(f"Collection {collection_name} not found.")
        return []
    
    query_embedding = get_embedding(query)
    
    # Build where clause for metadata filtering
    where_clause = {}
    filters = []
    
    if company:
        filters.append({"company": company})
    if role:
        filters.append({"role": role})
        
    if len(filters) == 1:
        where_clause = filters[0]
    elif len(filters) > 1:
        where_clause = {"$and": filters}

    # Query ChromaDB
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k,
        where=where_clause if where_clause else None,
        include=["metadatas", "documents", "distances"]
    )
    
    retrieved_data = []
    
    # Process results
    if results.get('documents') and len(results['documents']) > 0:
        docs = results['documents'][0]
        metas = results['metadatas'][0]
        dists = results['distances'][0]
        
        for doc, meta, dist in zip(docs, metas, dists):
            retrieved_data.append({
                "document": doc,
                "metadata": meta,
                "distance": dist
            })
            
    return retrieved_data

def calculate_topic_frequencies(retrieved_chunks: List[Dict[str, Any]]) -> Dict[str, float]:
    """
    Counts topic tags across retrieved chunks and normalizes to 100 (percentage).
    """
    if not retrieved_chunks:
        return {}
        
    total_chunks = len(retrieved_chunks)
    topic_counter = Counter()
    
    for chunk in retrieved_chunks:
        # metadata has 'topic' key
        topic = chunk.get("metadata", {}).get("topic", "General")
        if topic:
            # If multiple topics are comma separated
            topics = [t.strip() for t in topic.split(",")]
            for t in topics:
                topic_counter[t] += 1
                
    # Normalize to percentage (0 to 100)
    topic_frequencies = {
        topic: round((count / total_chunks) * 100, 2)
        for topic, count in topic_counter.items()
    }
    
    return topic_frequencies

def get_context_and_heatmap(
    query: str,
    company: str = None,
    role: str = None,
    top_k: int = 20,
    collection_name: str = "interview_experiences"
) -> Dict[str, Any]:
    """
    Main function to be called by downstream agents to get context and heatmap data.
    """
    chunks = retrieve_chunks(
        query=query, 
        collection_name=collection_name,
        company=company, 
        role=role, 
        top_k=top_k
    )
    
    topic_frequencies = calculate_topic_frequencies(chunks)
    
    return {
        "retrieved_chunks": chunks,
        "heatmap_data": topic_frequencies
    }

if __name__ == "__main__":
    print("--- Test: Retriever for ADP SDE Intern ---")
    
    collections = ["company_info", "interview_experiences", "dsa_topics"]
    for col in collections:
        print(f"\n==========================================")
        print(f"COLLECTION: {col}")
        print(f"==========================================")
        res = get_context_and_heatmap(
            query="Tell me about the process", 
            company="ADP", 
            role="SDE Intern", 
            top_k=5, 
            collection_name=col
        )
        
        print("\n[RETRIEVED CHUNKS]")
        for i, chunk in enumerate(res["retrieved_chunks"]):
            print(f"Chunk {i+1}: Distance={chunk['distance']}")
            print(f"Metadata: {chunk['metadata']}")
            print(f"Document: {chunk['document'][:100]}...\n")
            
        print("[HEATMAP DATA]")
        print(res["heatmap_data"])
