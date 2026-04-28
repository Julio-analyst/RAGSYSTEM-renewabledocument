"""
RAG System - Quick Start Guide

This module provides utility functions for quick testing and setup.
"""

import logging
from config import settings
from rag_system import RAGSystem
from database import init_db

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

def initialize_system():
    """Initialize the RAG system"""
    try:
        logger.info("Initializing database...")
        init_db()
        logger.info("✓ Database initialized")
        
        logger.info("Initializing RAG system...")
        rag = RAGSystem()
        logger.info("✓ RAG system ready")
        
        logger.info("✓ System initialization complete!")
        return rag
    except Exception as e:
        logger.error(f"✗ Initialization failed: {e}")
        return None

def test_rag_system():
    """Test the RAG system with a sample query"""
    rag = initialize_system()
    if not rag:
        return
    
    # Test query
    test_query = "Apa itu kebijakan RAG system ini?"
    logger.info(f"Testing with query: {test_query}")
    
    try:
        answer, sources = rag.query(test_query, top_k=3)
        logger.info(f"✓ Answer: {answer[:100]}...")
        logger.info(f"✓ Found {len(sources)} sources")
    except Exception as e:
        logger.error(f"✗ Query test failed: {e}")

if __name__ == "__main__":
    logger.info("=" * 50)
    logger.info("RAG System Quick Start")
    logger.info("=" * 50)
    initialize_system()
    logger.info("\nTo start the server, run: python app.py")
