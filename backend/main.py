import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(
    title="RAG System API",
    description="Retrieval-Augmented Generation API for document processing",
    version="1.0.0"
)

# CORS configuration
origins = [
    "http://localhost",
    "http://localhost:3000",
    "http://localhost:5173",
    "http://127.0.0.1:3000",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Root endpoint
@app.get("/")
async def root():
    return {
        "message": "RAG System API is running ✓",
        "version": "1.0.0",
        "docs": "http://localhost:8000/docs"
    }

# Health check endpoint
@app.get("/health")
async def health_check():
    """Check all credentials and system status"""
    from config import settings
    import logging
    import datetime
    
    logger = logging.getLogger(__name__)
    
    # Check credentials
    has_openai = bool(settings.openai_api_key and len(settings.openai_api_key) > 10)
    has_pinecone = bool(settings.pinecone_api_key and len(settings.pinecone_api_key) > 10)
    
    # Test RAG System
    rag_ready = False
    rag_status = "❌ Not initialized"
    try:
        from rag_system import RAGSystem
        rag = RAGSystem()
        if rag.is_ready:
            rag_ready = True
            rag_status = "✓ Ready"
        else:
            rag_status = "⚠️  Not ready - check API keys"
    except Exception as e:
        rag_status = f"❌ Error: {str(e)[:50]}"
    
    # Overall status
    all_ready = has_openai and has_pinecone and rag_ready
    overall_status = "✓ ALL SYSTEMS READY" if all_ready else "⚠️  MISSING CREDENTIALS"
    
    return {
        "overall_status": overall_status,
        "timestamp": datetime.datetime.utcnow().isoformat(),
        "credentials": {
            "openai_api_key": {
                "status": "✓ configured" if has_openai else "❌ missing or invalid",
                "configured": has_openai
            },
            "pinecone_api_key": {
                "status": "✓ configured" if has_pinecone else "❌ missing or invalid",
                "configured": has_pinecone,
                "environment": settings.pinecone_environment,
                "index": settings.pinecone_index_name
            }
        },
        "systems": {
            "database": {
                "type": "SQLite",
                "path": settings.database_url,
                "status": "✓ ready"
            },
            "rag_system": {
                "status": rag_status,
                "model": settings.openai_model,
                "embedding_model": settings.embedding_model,
                "vector_db": settings.vector_db_type
            }
        },
        "endpoints": {
            "upload_document": "POST /api/documents/upload",
            "list_documents": "GET /api/documents",
            "delete_document": "DELETE /api/documents/{id}",
            "search_query": "POST /api/query/search",
            "query_history": "GET /api/query/history",
            "documentation": "/docs"
        },
        "ready_to_use": all_ready
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
