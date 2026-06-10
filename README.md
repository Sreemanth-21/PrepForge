# PrepForge
AI-powered multi-agent interview preparation platform

## What it does
- Company-specific interview probability heatmaps
- STAR-scored mock HR feedback  
- Personalized 7-day preparation roadmaps
- Session memory across visits

## Tech Stack
- Frontend: Next.js + Tailwind CSS → Vercel
- Backend: FastAPI + Google ADK → Render
- Agents: 5 specialized Gemini-powered agents
- RAG: ChromaDB + Gemini text-embedding-004
- Memory: MongoDB Atlas

## Local Setup
### Backend
cd backend
pip install -r requirements.txt
python rag/ingest.py  # populate ChromaDB
uvicorn main:app --reload

### Frontend
cd frontend
npm install
npm run dev

## Environment Variables
GEMINI_API_KEY=your_key
MONGODB_URI=your_atlas_uri

## Architecture
User Input → Root Orchestrator → 5 Agents → Final Report JSON

## MongoDB Atlas Setup
1. Go to mongodb.com/atlas → create free cluster
2. Database Access → add user with readWrite role
3. Network Access → allow 0.0.0.0/0 (all IPs for Render)
4. Connect → get connection string
5. Add to .env as MONGODB_URI

## Deployment Instructions

### Backend (Render):
1. Push code to GitHub
2. Go to render.com → New Web Service
3. Connect GitHub repo
4. Root directory: backend
5. Add env vars: GEMINI_API_KEY, MONGODB_URI, CHROMA_PATH
6. Deploy → copy the URL

### Frontend (Vercel):
1. Go to vercel.com → New Project  
2. Import GitHub repo
3. Root directory: frontend
4. Add env var: NEXT_PUBLIC_API_URL = your Render URL
5. Deploy → copy the URL
