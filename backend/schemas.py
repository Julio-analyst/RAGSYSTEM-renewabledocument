from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

# Document schemas
class DocumentBase(BaseModel):
    filename: str
    document_type: str  # PDF, DOCX, TXT
    
class DocumentCreate(DocumentBase):
    content: str

class DocumentResponse(DocumentBase):
    id: int
    created_at: datetime
    updated_at: datetime
    total_chunks: int
    
    class Config:
        from_attributes = True

# Query schemas
class QueryRequest(BaseModel):
    query: str
    top_k: int = 5
    threshold: float = 0.7

class SourceReference(BaseModel):
    document_id: int
    filename: str
    page: int
    chunk_index: int
    score: float
    text_sample: str

class QueryResponse(BaseModel):
    query: str
    answer: str
    sources: List[SourceReference]
    confidence: float
    timestamp: datetime

# Authentication schemas
class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

class UserLogin(BaseModel):
    username: str
    password: str

# Chunk schema for internal use
class DocumentChunk(BaseModel):
    id: int
    document_id: int
    chunk_index: int
    content: str
    embedding: Optional[List[float]] = None
    
    class Config:
        from_attributes = True
