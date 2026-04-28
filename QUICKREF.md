# RAG System - Quick Reference

## 🚀 Quick Start (Copy-Paste Commands)

### Terminal 1: Backend
```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
# Edit .env with your API keys
python app.py
```

### Terminal 2: Frontend
```powershell
cd frontend
npm install
npm run dev
```

### Terminal 3: PostgreSQL (Optional - use Docker)
```powershell
docker run -d -p 5432:5432 -e POSTGRES_PASSWORD=password postgres:15
```

## 🔑 API Keys Needed

1. **OpenAI**: https://platform.openai.com/api-keys
2. **Pinecone**: https://app.pinecone.io
3. **PostgreSQL**: Local or docker

## 📡 Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `http://localhost:8000/docs` | GET | API Documentation |
| `http://localhost:8000/health` | GET | Health check |
| `http://localhost:8000/api/documents/upload` | POST | Upload file |
| `http://localhost:8000/api/query/search` | POST | Search query |
| `http://localhost:5173` | GET | Frontend UI |

## 📁 Key Files

- `backend/rag_system.py` - RAG logic
- `backend/routes_query.py` - Query API
- `backend/routes_documents.py` - Upload API
- `frontend/src/App.tsx` - Main UI
- `frontend/src/services/apiClient.ts` - API client

## 🔧 Configuration

Edit `backend/.env`:
```
OPENAI_API_KEY=your_key
PINECONE_API_KEY=your_key
DATABASE_URL=postgresql://user:pass@localhost/rag_db
```

## 📖 Documentation

- `README.md` - Overview
- `SETUP.md` - Setup instructions
- `GETTING_STARTED.md` - This file
- `DEVELOPMENT.md` - Development guide
- `backend/README.md` - Backend docs
- `frontend/README.md` - Frontend docs

## 💾 Database

```bash
# Connect to PostgreSQL
psql postgresql://user:password@localhost:5432/rag_db

# View documents
SELECT * FROM documents;

# View queries
SELECT * FROM search_queries;
```

## 🐳 Docker (Alternative)

```bash
# Copy .env.example to .env and fill in API keys
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs backend
docker-compose logs frontend
```

## ✨ Features

| Feature | Status |
|---------|--------|
| Document Upload | ✅ |
| PDF Processing | ✅ |
| DOCX Processing | ✅ |
| TXT Processing | ✅ |
| Semantic Search | ✅ |
| Source References | ✅ |
| Query History | ✅ |
| Confidence Scoring | ✅ |
| API Documentation | ✅ |
| Docker Support | ✅ |

## 🎯 Typical Workflow

1. Start backend: `python app.py`
2. Start frontend: `npm run dev`
3. Open http://localhost:5173
4. Upload PDF document
5. Type query
6. Get answer with sources
7. View refs for sources

## ⚡ Performance Tips

- Use Pinecone for production (not local)
- Chunk size: 500 characters optimal
- Top-k: 5 sources default
- Cache frequent queries
- Monitor execution times

## 🔌 API Examples

### Upload Document
```bash
curl -X POST "http://localhost:8000/api/documents/upload" \
  -F "file=@document.pdf"
```

### Search Query
```bash
curl -X POST "http://localhost:8000/api/query/search" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What is this about?",
    "top_k": 5,
    "threshold": 0.7
  }'
```

### Get History
```bash
curl "http://localhost:8000/api/query/history?skip=0&limit=10"
```

## 🐛 Common Issues

| Issue | Fix |
|-------|-----|
| Port 8000 in use | Change port in `app.py` |
| Port 5173 in use | Vite will use next available |
| API key error | Check `.env` spelling |
| Can't connect to DB | Verify PostgreSQL running |
| Slow responses | Reduce chunk size |

## 📊 Project Structure

```
test/
├── backend/  (Python + FastAPI)
├── frontend/ (React + TypeScript)
├── docs/     (Documentation)
└── docker-compose.yml
```

## 🎓 Learn More

- Start with `README.md` for overview
- Read `SETUP.md` for detailed setup
- Check `DEVELOPMENT.md` for architecture
- View API docs at http://localhost:8000/docs

## 🚀 Ready to Deploy?

See `DEVELOPMENT.md` for deployment options:
- Docker
- Heroku
- AWS
- Azure

---

**Questions?** Check the documentation files or API docs!
