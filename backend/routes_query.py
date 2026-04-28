from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
import logging
import time
from datetime import datetime

from schemas import QueryRequest, QueryResponse, SourceReference
from rag_system import RAGSystem
from models import SearchQuery
from database import get_db

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/query", tags=["query"])

rag_system = RAGSystem()

@router.post("/search", response_model=QueryResponse)
async def search_query(request: QueryRequest, db: Session = Depends(get_db)):
    """Search documents using RAG"""
    try:
        logger.info(f"🔍 Processing query: {request.query[:50]}...")
        start_time = time.time()
        
        # Query RAG system
        answer, sources = rag_system.query(request.query, top_k=request.top_k)
        
        execution_time = time.time() - start_time
        
        # Calculate confidence
        confidence = min(len(sources) / request.top_k, 1.0) if sources else 0.0
        
        # Format sources
        formatted_sources = [
            SourceReference(
                document_id=source.get("document_id", i),
                filename=source.get("filename", "Unknown"),
                page=source.get("page", 1),
                chunk_index=source.get("chunk_index", 0),
                score=source.get("score", 0.0),
                text_sample=source.get("text_sample", "")
            )
            for i, source in enumerate(sources)
        ]
        
        # Save query to database (optional, for history)
        try:
            search_query_record = SearchQuery(
                query_text=request.query,
                answer_text=answer[:500],  # Truncate for storage
                confidence_score=confidence,
                num_sources=len(sources),
                execution_time=execution_time
            )
            db.add(search_query_record)
            db.commit()
        except Exception as e:
            logger.warning(f"Could not save query to history: {e}")
            db.rollback()
        
        logger.info(f"✓ Query completed in {execution_time:.2f}s with {len(sources)} sources")
        
        return QueryResponse(
            query=request.query,
            answer=answer,
            sources=formatted_sources,
            confidence=confidence,
            timestamp=datetime.utcnow()
        )
    
    except Exception as e:
        logger.error(f"❌ Error in search query: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/history")
async def get_query_history(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    """Get query history"""
    try:
        queries = db.query(SearchQuery).order_by(SearchQuery.id.desc()).offset(skip).limit(limit).all()
        logger.info(f"📋 Retrieved {len(queries)} queries from history")
        return queries
    except Exception as e:
        logger.error(f"❌ Error retrieving query history: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
