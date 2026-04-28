import logging
import sys
from main import app
from routes_documents import router as documents_router
from routes_query import router as query_router
from database import init_db
from rag_system import RAGSystem

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

logger.info("=" * 60)
logger.info("🚀 RAG System API - Initialization")
logger.info("=" * 60)

# Initialize database
logger.info("📊 Initializing database...")
try:
    init_db()
    logger.info("✓ Database initialized successfully")
except Exception as e:
    logger.error(f"❌ Database initialization failed: {e}")

# Initialize RAG System
logger.info("🤖 Initializing RAG System...")
rag_system = RAGSystem()

# Include routers
logger.info("📡 Loading API routes...")
app.include_router(documents_router)
app.include_router(query_router)
logger.info("✓ Routes loaded successfully")

# Startup event
@app.on_event("startup")
async def startup_event():
    logger.info("=" * 60)
    logger.info("✓✓✓ RAG System API is READY!")
    logger.info("=" * 60)
    logger.info("📚 API Documentation: http://localhost:8000/docs")
    logger.info("🏥 Health Check: http://localhost:8000/health")
    logger.info("=" * 60)

# Shutdown event
@app.on_event("shutdown")
async def shutdown_event():
    logger.info("🛑 RAG System API shutting down...")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
