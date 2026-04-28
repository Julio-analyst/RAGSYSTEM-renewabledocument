# RAG System Development Guide

## Architecture Overview

```
User Interface (React)
        ↓
API Gateway (FastAPI)
        ↓
┌───────────────────────────────┐
│     Document Pipeline         │
│  PDF/DOCX → Extraction →      │
│  Chunking → Embeddings →      │
│  Vector DB (Pinecone)         │
└───────────────────────────────┘
        ↓
┌───────────────────────────────┐
│     Query Pipeline            │
│  Question → Embedding →       │
│  Semantic Search →            │
│  RAG Prompt → GPT-4 →         │
│  Answer with Sources          │
└───────────────────────────────┘
        ↓
PostgreSQL (Metadata & History)
```

## Development Workflow

### 1. Local Development

```bash
# Terminal 1: Backend
cd backend
.\venv\Scripts\Activate.ps1  # Windows
python app.py

# Terminal 2: Frontend
cd frontend
npm run dev

# Terminal 3: Database (if using Docker)
docker run -d -p 5432:5432 -e POSTGRES_PASSWORD=password postgres:15
```

### 2. API Documentation

Visit http://localhost:8000/docs for interactive API documentation

### 3. Frontend Development

- Hot reload enabled via Vite
- Tailwind CSS for styling
- React hooks for state management

### 4. Database Migrations

For schema changes, update `models.py` and reinitialize:
```python
from database import init_db
init_db()  # Creates/updates tables
```

## Key Components

### Backend

1. **main.py** - FastAPI initialization
2. **rag_system.py** - RAG logic using LangChain
3. **document_processor.py** - Parse and chunk documents
4. **routes_*.py** - API endpoints
5. **models.py** - Database schema
6. **config.py** - Configuration management

### Frontend

1. **components/** - Reusable React components
2. **services/apiClient.ts** - HTTP client
3. **types/index.ts** - TypeScript types
4. **App.tsx** - Main application

## Adding New Features

### Adding a New API Route

```python
# In routes_feature.py
from fastapi import APIRouter

router = APIRouter(prefix="/api/feature", tags=["feature"])

@router.get("/")
async def get_feature():
    return {"status": "ok"}

# In app.py
from routes_feature import router as feature_router
app.include_router(feature_router)
```

### Adding a New Component

```tsx
// In src/components/NewComponent.tsx
import React from 'react';

interface Props {
  title: string;
}

export const NewComponent: React.FC<Props> = ({ title }) => {
  return <div>{title}</div>;
};

// In App.tsx
import { NewComponent } from './components';
```

## Performance Tips

1. **Chunk Size**: Optimize around 500 characters for best results
2. **Top K**: 5 sources is usually optimal (vs 3-10)
3. **Confidence Score**: Only show high-confidence results
4. **Caching**: Query results are cached in PostgreSQL
5. **Batch Processing**: Use bulk operations for bulk uploads

## Debugging

### Backend
```python
import logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)
logger.debug("Debug message")
```

### Frontend
```tsx
console.log('Debug:', variable);
// Use React DevTools for component inspection
```

### Database
```bash
psql postgresql://user:password@localhost/rag_db
SELECT * FROM documents;
SELECT * FROM search_queries;
```

## Testing

### Backend Unit Tests
```bash
cd backend
pytest
```

### Frontend Component Tests
```bash
cd frontend
npm run test
```

### Integration Testing
```bash
# Upload a test document
# Submit a test query
# Verify response structure
```

## Security Considerations

1. Never commit `.env` files
2. Use strong secret keys in production
3. Validate all user inputs
4. Use JWT tokens for API authentication
5. Enable HTTPS in production
6. Rate limit API endpoints

## Deployment

### Docker Deployment
```bash
docker-compose up -d
```

### Cloud Deployment
- Backend: Deploy to AWS Lambda, Google Cloud Functions, or Azure Functions
- Frontend: Deploy to Vercel, Netlify, or AWS S3 + CloudFront
- Database: Use managed PostgreSQL services
- Vector DB: Pinecone already cloud-hosted

## Monitoring

Track these metrics:
- Query response times
- Confidence scores
- Document upload success rate
- API error rates
- Database performance

## Troubleshooting

| Issue | Solution |
|-------|----------|
| API key errors | Verify keys in .env |
| Database connection failed | Check PostgreSQL is running |
| Pinecone connection error | Verify API key and environment |
| Slow queries | Increase chunk size, optimize model |
| Frontend shows blank | Check console for errors |

## Resources

- API Docs: http://localhost:8000/docs
- Frontend: http://localhost:5173
- Database: postgresql://localhost:5432/rag_db
