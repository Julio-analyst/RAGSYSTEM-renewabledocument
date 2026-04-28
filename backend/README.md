# RAG System - Backend Documentation

## Setup Backend

### Prerequisites
- Python 3.10 or higher
- pip package manager

### Installation

```bash
cd backend
pip install -r requirements.txt
```

### Environment Configuration

Copy `.env.example` to `.env` and fill in your credentials:

```bash
cp .env.example .env
```

**Required credentials:**
- `OPENAI_API_KEY`: Get from https://platform.openai.com/api-keys
- `PINECONE_API_KEY`: Get from https://app.pinecone.io
- `DATABASE_URL`: PostgreSQL connection string

### Running the Server

```bash
python app.py
```

Or with uvicorn directly:

```bash
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at http://localhost:8000
API documentation: http://localhost:8000/docs (Swagger UI)

## API Endpoints

### Documents
- `POST /api/documents/upload` - Upload a document
- `GET /api/documents` - List all documents
- `DELETE /api/documents/{id}` - Delete a document

### Query
- `POST /api/query/search` - Search documents with RAG
- `GET /api/query/history` - Get query history

### Health
- `GET /health` - Check API health
- `GET /` - API root

## Architecture

### Components

1. **RAG System** (`rag_system.py`)
   - Uses LangChain for orchestration
   - OpenAI embeddings for semantic search
   - Pinecone for vector storage
   - GPT-4 for answer generation

2. **Document Processor** (`document_processor.py`)
   - Supports PDF, DOCX, TXT formats
   - Automatic text chunking
   - Metadata extraction

3. **Database** (`models.py`, `database.py`)
   - PostgreSQL for persistent storage
   - Document metadata tracking
   - Query history
   - User management

4. **Routes** (`routes_documents.py`, `routes_query.py`)
   - RESTful API endpoints
   - Error handling
   - Request validation

## Configuration

See `config.py` for all available settings:
- LLM model selection
- Vector DB configuration
- Database connection
- Security settings
- Logging levels

## Performance Optimization

- Use Pinecone for production (scales automatically)
- Document chunking optimized for semantic relevance
- Query results cached in database
- Connection pooling for database

## Security

- API protected with JWT tokens
- Password hashing with bcrypt
- Environment variables for sensitive data
- CORS configured for frontend communication
