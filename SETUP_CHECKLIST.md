# ✅ RAG System Setup Checklist

Panduan step-by-step untuk setup RAG System di device baru.

---

## 📋 Pre-Setup Checklist

Pastikan Anda punya:

- [ ] Python 3.9+ installed
- [ ] Node.js 16+ installed  
- [ ] Git installed
- [ ] OpenAI API key (dari https://platform.openai.com/api-keys)
- [ ] Pinecone API key (dari https://app.pinecone.io)
- [ ] Pinecone index dibuat dengan **512 dimensions**
- [ ] Text editor/IDE (VS Code recommended)

---

## 🔧 Setup Steps

### Step 1: Clone Repository

```bash
git clone <your-repo-url>
cd test
```

- [ ] Repository cloned
- [ ] Folder `backend/` dan `frontend/` ada

### Step 2: Backend Setup

#### 2.1 Virtual Environment

```bash
cd backend
python -m venv .venv
```

**Windows:**
```bash
.venv\Scripts\activate
```

**macOS/Linux:**
```bash
source .venv/bin/activate
```

- [ ] Virtual environment created
- [ ] Virtual environment activated (lihat `(.venv)` di terminal)

#### 2.2 Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

- [ ] pip upgraded
- [ ] requirements.txt installed (no errors)

#### 2.3 Setup Environment Variables

```bash
# Copy template
copy .env.example .env

# Open di text editor dan isi:
OPENAI_API_KEY=sk-proj-xxxxx
PINECONE_API_KEY=pcsk_xxxxx
PINECONE_ENVIRONMENT=us-east-1
PINECONE_INDEX_NAME=testing
```

- [ ] `.env` file created
- [ ] OpenAI API key filled in
- [ ] Pinecone API key filled in
- [ ] Database URL configured
- [ ] `.env` file NOT committed to git

#### 2.4 Test Backend

```bash
python app.py
```

**Expected output:**
```
✓ Database tables created successfully
✓ OpenAI embeddings initialized
✓ Pinecone connected
✓ RAG System ready!
✓ Routes loaded successfully
✓ RAG System API is READY!
INFO: Uvicorn running on http://0.0.0.0:8000
INFO: Application startup complete
```

- [ ] Backend started successfully
- [ ] No errors in console
- [ ] http://localhost:8000/docs accessible
- [ ] http://localhost:8000/health returns 200

---

### Step 3: Frontend Setup

**Di terminal BARU:**

```bash
cd frontend
npm install
```

- [ ] npm dependencies installed
- [ ] No critical errors

#### 3.1 Start Dev Server

```bash
npm run dev
```

**Expected output:**
```
VITE v5.x.x ready in xxx ms

➜  Local:   http://localhost:5173/
```

- [ ] Frontend dev server running
- [ ] http://localhost:5173/ loads without errors
- [ ] No blank page or console errors

---

## 🎯 First Run Tests

### Test Backend

**Terminal with Backend:**

```bash
# Cek health
curl http://localhost:8000/health
```

Expected response: Status = "ready"

- [ ] Health check returns 200

### Test Frontend

Open http://localhost:5173 in browser:

- [ ] Page loads successfully
- [ ] UI visible (not blank)
- [ ] Upload box visible
- [ ] Query input box visible
- [ ] No console errors (F12 > Console)

### Test Upload

1. Create test file: `test.txt` dengan content:
```
Ini adalah dokumen test.
RAG System adalah teknologi untuk semantic search.
```

2. Upload via UI:
   - [ ] File upload works
   - [ ] Success message appears
   - [ ] No errors in browser console

### Test Query

1. Query: `Apa itu RAG System?`
   - [ ] Query submitted successfully
   - [ ] Answer received (not timeout)
   - [ ] Source references shown
   - [ ] Confidence score displayed

---

## 📁 Files to Check

After setup, verify these files exist:

```
test/
├── .env                          ✓ (created)
├── .env.example                  ✓ (template)
├── .gitignore                    ✓ (git ignored)
├── README.md                     ✓ (documentation)
├── SETUP_CHECKLIST.md            ✓ (this file)
│
├── backend/
│   ├── .env                      ✓ (with keys)
│   ├── .env.example              ✓ (template)
│   ├── .venv/                    ✓ (virtual env)
│   ├── requirements.txt          ✓ (installed)
│   └── *.py files                ✓ (all code)
│
└── frontend/
    ├── node_modules/             ✓ (installed)
    ├── package.json              ✓ (dependencies)
    ├── package-lock.json         ✓ (lock file)
    └── src/                      ✓ (source code)
```

---

## 🐛 Common Issues & Fixes

### ❌ Python not found

**Fix:**
```bash
python --version  # or python3 --version
```

If not found, install from python.org

### ❌ "Could not find a version that satisfies the requirement"

**Fix:**
```bash
pip install --upgrade pip
pip install -r requirements.txt --upgrade
```

### ❌ Port 8000 already in use

**Fix:**
```bash
# Kill process on port 8000
# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# macOS/Linux:
lsof -i :8000
kill -9 <PID>
```

### ❌ Port 5173 already in use

**Fix:**
```bash
# Same as above, just change port number
npm run dev -- --port 5174
```

### ❌ "ModuleNotFoundError"

**Fix:**
```bash
cd backend
pip install -r requirements.txt --force-reinstall
```

### ❌ Vector dimension error

**Fix:**
Edit `backend/rag_system.py`, add `dimensions=512` ke OpenAI embeddings

### ❌ CORS error in browser

**Fix:**
- Pastikan backend running di port 8000
- Cek vite.config.ts proxy setting
- Hard refresh browser (Ctrl+Shift+R)

---

## 🚀 Next Steps

After successful setup:

- [ ] Upload sample documents
- [ ] Test queries dengan berbagai dokumen
- [ ] Check query history
- [ ] Monitor API response times
- [ ] Optimize prompt engineering
- [ ] Setup production database (PostgreSQL)
- [ ] Deploy ke cloud (Heroku/Railway/Render)

---

## 📞 Troubleshooting Resources

1. **API Documentation**: http://localhost:8000/docs
2. **Health Check**: http://localhost:8000/health
3. **Browser Console**: F12 > Console tab
4. **Backend Logs**: Terminal running backend
5. **Frontend Logs**: Terminal running frontend

---

## ✨ Optional: IDE Setup

### VS Code

1. Install extensions:
   - Python
   - FastAPI
   - React Development
   - ES7+ React/Redux/React-Native snippets
   - Tailwind CSS IntelliSense

2. Setup Python interpreter:
   - Ctrl+Shift+P > Python: Select Interpreter
   - Choose `.venv` folder

3. Setup debugger:
   - Create `.vscode/launch.json`:
```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Python: FastAPI",
      "type": "python",
      "request": "launch",
      "program": "${workspaceFolder}/backend/app.py",
      "console": "integratedTerminal"
    }
  ]
}
```

---

## 📝 Notes

- **Never commit `.env` file** - Check `.gitignore`
- **Keep API keys safe** - Don't share or expose
- **Update regularly** - `pip install -r requirements.txt --upgrade`
- **Monitor costs** - OpenAI charges for API usage
- **Test locally first** - Before deploying to production

---

## ✅ Final Checklist

- [ ] Backend running on http://localhost:8000
- [ ] Frontend running on http://localhost:5173
- [ ] Document upload works
- [ ] Query search works
- [ ] Sources displayed correctly
- [ ] Confidence scores shown
- [ ] No console errors
- [ ] API docs accessible
- [ ] Health check passing
- [ ] Ready to deploy!

---

**Happy coding! 🎉**

Jika ada pertanyaan, cek README.md atau buka issue di GitHub.
