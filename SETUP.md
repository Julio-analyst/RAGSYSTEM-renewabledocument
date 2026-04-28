# Setup Instructions

## Windows PowerShell Setup

### Step 1: Backend Setup

```powershell
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Copy environment template
Copy-Item .env.example .env

# Edit .env with your API keys (use any text editor)
# Then start the server:
python app.py
```

### Step 2: Frontend Setup (New PowerShell Terminal)

```powershell
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

## MacOS/Linux Setup

### Step 1: Backend Setup

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API keys
python app.py
```

### Step 2: Frontend Setup (New Terminal)

```bash
cd frontend
npm install
npm run dev
```

## 🔑 Getting API Keys

### OpenAI API Key
1. Visit https://platform.openai.com/api-keys
2. Click "Create new secret key"
3. Copy the key
4. Paste in `.env` as `OPENAI_API_KEY`

### Pinecone API Key
1. Visit https://app.pinecone.io
2. Create a new project
3. Get your API key
4. Create an index named "rag-documents"
5. Paste in `.env` as `PINECONE_API_KEY`

### PostgreSQL Database
Option A: Local Installation
```bash
# Windows
# Download from https://www.postgresql.org/download/windows/

# Mac (using Homebrew)
brew install postgresql

# Linux (Ubuntu)
sudo apt-get install postgresql postgresql-contrib
```

Option B: Use Docker
```bash
docker run -d \
  --name postgres \
  -e POSTGRES_PASSWORD=password \
  -e POSTGRES_DB=rag_db \
  -p 5432:5432 \
  postgres:15
```

Database URL format:
```
postgresql://user:password@localhost:5432/rag_db
```

## 🚀 Verification

Backend is ready when you see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

Frontend is ready when you see:
```
  VITE v5.0.0  ready in xxx ms
  
  ➜  Local:   http://localhost:5173/
```

Then open http://localhost:5173 in your browser!

## 📋 Checklist

- [ ] Python 3.10+ installed
- [ ] npm/Node.js installed
- [ ] OpenAI API key acquired
- [ ] Pinecone account created
- [ ] PostgreSQL installed/running
- [ ] Backend dependencies installed
- [ ] Frontend dependencies installed
- [ ] API keys in `.env` file
- [ ] Backend running on port 8000
- [ ] Frontend running on port 5173
- [ ] Can upload documents
- [ ] Can submit queries
