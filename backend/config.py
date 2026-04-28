from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # OpenAI
    openai_api_key: Optional[str] = None
    openai_model: str = "gpt-4o-mini"
    
    # Pinecone
    pinecone_api_key: Optional[str] = None
    pinecone_environment: str = "us-west-1-gcp"
    pinecone_index_name: str = "testing"
    
    # Database (use PostgreSQL)
    database_url: str = "postgresql://user:password@localhost:5432/rag_db"
    
    # JWT
    secret_key: str = "your-super-secret-key-change-this-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    # Application
    log_level: str = "INFO"
    debug: bool = True
    
    # Vector DB (now using pinecone with fallback)
    vector_db_type: str = "pinecone"
    embedding_model: str = "text-embedding-3-small"
    
    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()
