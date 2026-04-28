# 🤖 RAG System - Retrieval-Augmented Generation

Sistem RAG terpadu yang memungkinkan upload dokumen dan melakukan pertanyaan cerdas dengan jawaban berdasarkan konten dokumen menggunakan OpenAI GPT-4, embeddings, dan Pinecone vector database.

<div align="center">

![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python)
![TypeScript](https://img.shields.io/badge/TypeScript-5.0+-blue?logo=typescript)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104-green?logo=fastapi)
![React](https://img.shields.io/badge/React-18.0-blue?logo=react)
![License](https://img.shields.io/badge/License-MIT-brightgreen)

</div>

---

## ✨ Fitur Utama

- 📄 **Upload Dokumen**: Dukung PDF, DOCX, TXT dengan auto-processing
- 🔍 **Smart Search**: Semantic search menggunakan vector embeddings
- 🧠 **AI Responses**: Jawaban dari GPT-4o-mini dengan context dari dokumen
- 💾 **Database**: SQLite/PostgreSQL untuk metadata dan query history
- 📊 **Confidence Score**: Indikator kepercayaan jawaban hasil search
- 🎨 **Modern UI**: React + Tailwind CSS dengan responsive design
- 📚 **Source References**: Tampilkan sumber dan relevance score setiap jawaban
- ⚡ **Fast Processing**: Optimized chunking dan vector search

---

## 🛠️ Tech Stack

| Category | Technology |
|----------|-----------|
| **Backend** | FastAPI, Python 3.9+ |
| **Vector DB** | Pinecone (cloud-hosted) |
| **LLM** | OpenAI (GPT-4o-mini + embeddings) |
| **RAG Framework** | LangChain |
| **Database** | SQLite (dev) / PostgreSQL (prod) |
| **Frontend** | React 18, TypeScript, Vite |
| **Styling** | Tailwind CSS |
| **HTTP Client** | Axios |

---

## 📋 Prerequisites

Sebelum setup, pastikan Anda punya:

- **Python 3.9+** (tested on 3.14.3)
- **Node.js 16+** dan npm/yarn
- **API Keys:**
  - OpenAI: https://platform.openai.com/api-keys
  - Pinecone: https://app.pinecone.io (buat index dengan 512 dimensions)
- **Text Editor/IDE:** VS Code, PyCharm, dll

---

## 📥 Installation Guide (Step-by-Step)

### STEP 1️⃣: Clone Repository

```bash
git clone <repository-url>
cd test
```

### STEP 2️⃣: Backend Setup

#### 2.1 Buat Virtual Environment

**Windows:**
```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
```

**macOS/Linux:**
```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
```

#### 2.2 Install Dependencies

```bash
pip install -r requirements.txt
```

*Jika error terjadi, update pip dulu:*
```bash
pip install --upgrade pip
```

#### 2.3 Setup Environment Variables

Buat file `.env` di folder `backend/` dengan isi:

```env
# OpenAI Configuration
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxx
OPENAI_MODEL=gpt-4o-mini

# Pinecone Configuration
PINECONE_API_KEY=pcsk_xxxxxxxxxxxxxx
PINECONE_ENVIRONMENT=us-east-1
PINECONE_INDEX_NAME=testing

# Database Configuration
DATABASE_URL=sqlite:///./rag_system.db

# Application Settings
LOG_LEVEL=INFO
DEBUG=True
SECRET_KEY=your-secret-key-here
```

**⚠️ PENTING:** Jangan commit `.env` ke repository!

#### 2.4 Jalankan Backend

```bash
python app.py
```

✅ Seharusnya lihat: `INFO: Uvicorn running on http://0.0.0.0:8000`

**Cek kesehatan:**
- API Docs: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

### STEP 3️⃣: Frontend Setup

#### 3.1 Install Dependencies

**Di terminal baru**, navigasi ke folder frontend:

```bash
cd frontend
npm install
```

#### 3.2 Jalankan Dev Server

```bash
npm run dev
```

✅ Seharusnya lihat: `Local: http://localhost:5173/`

---

## 🚀 Menggunakan Sistem

### Via Web UI (Recommended)

1. **Buka browser**: http://localhost:5173
2. **Upload Dokumen**:
   - Drag & drop file ke area upload
   - Atau klik untuk browse file
   - Support: PDF, DOCX, TXT
3. **Tanyakan**:
   - Ketik pertanyaan di field "Pertanyaan Anda"
   - Klik tombol "Cari"
4. **Lihat Hasil**:
   - Jawaban dengan confidence score
   - Sumber referensi dari dokumen

### Via API (cURL/Postman)

**Upload Document:**
```bash
curl -X POST http://localhost:8000/api/documents/upload \
  -F "file=@document.pdf"
```

**Search:**
```bash
curl -X POST http://localhost:8000/api/query/search \
  -H "Content-Type: application/json" \
  -d '{
    "query": "apa itu RAG system?",
    "top_k": 5
  }'
```

**Get History:**
```bash
curl http://localhost:8000/api/query/history?skip=0&limit=10
```

---

## 📚 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| **POST** | `/api/documents/upload` | Upload dokumen baru |
| **GET** | `/api/documents` | List semua dokumen |
| **DELETE** | `/api/documents/{id}` | Hapus dokumen |
| **POST** | `/api/query/search` | Tanyakan sesuatu |
| **GET** | `/api/query/history` | Riwayat query |
| **GET** | `/health` | Health check |
| **GET** | `/docs` | Swagger UI |

---

## 🔧 Konfigurasi

### Mengubah Model OpenAI

Edit `backend/config.py`:
```python
openai_model: str = "gpt-4o-mini"  # ubah ke model lain jika butuh
embedding_model: str = "text-embedding-3-small"
```

### Mengubah Database ke PostgreSQL

Edit `backend/.env`:
```env
DATABASE_URL=postgresql://user:password@localhost:5432/rag_db
```

### Mengubah Pinecone Index

Edit `backend/.env`:
```env
PINECONE_INDEX_NAME=your-index-name
PINECONE_ENVIRONMENT=your-region
```

---

## 🐛 Troubleshooting

### ❌ Error: "Vector dimension 1536 does not match the dimension of the index 512"

**Solusi**: Pinecone index dimension harus 512. Edit `backend/rag_system.py` line ~24:
```python
self.embeddings = OpenAIEmbeddings(
    model=settings.embedding_model,
    api_key=settings.openai_api_key,
    dimensions=512  # ← Tambah ini
)
```

### ❌ Error: "UNIQUE constraint failed: documents.content_hash"

**Solusi**: File sudah diupload sebelumnya. Sistem akan otomatis menghapus versi lama dan upload yang baru.

### ❌ Backend not connecting to Pinecone

**Cek:**
1. API key benar di `.env`
2. Index "testing" sudah dibuat di Pinecone dashboard
3. Environment di `.env` sesuai (`us-east-1` default)
4. Koneksi internet stabil

### ❌ Frontend blank/tidak loading

**Solusi:**
1. Hard refresh: `Ctrl+Shift+R`
2. Clear cache: Ctrl+Shift+Delete
3. Cek browser console (F12) untuk errors
4. Pastikan backend running di port 8000

### ❌ "ModuleNotFoundError: No module named 'xxx'"

**Solusi:**
```bash
cd backend
.venv\Scripts\activate  # atau source .venv/bin/activate
pip install -r requirements.txt --upgrade
```

---

## 📁 Project Structure

```
test/
├── backend/
│   ├── app.py                 # FastAPI app setup
│   ├── main.py                # Routes & health check
│   ├── config.py              # Configuration
│   ├── database.py            # SQLAlchemy ORM
│   ├── models.py              # Database models
│   ├── schemas.py             # Pydantic validators
│   ├── rag_system.py          # RAG core logic
│   ├── document_processor.py  # Document parsing
│   ├── routes_documents.py    # Document API
│   ├── routes_query.py        # Query API
│   ├── requirements.txt
│   └── .env                   # Environment vars
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── DocumentUploader.tsx
│   │   │   ├── QueryInterface.tsx
│   │   │   └── QueryResult.tsx
│   │   ├── services/
│   │   │   └── apiClient.ts
│   │   ├── types/
│   │   │   └── index.ts
│   │   ├── App.tsx
│   │   ├── main.tsx
│   │   └── index.css
│   ├── package.json
│   ├── vite.config.ts
│   └── tailwind.config.js
│
└── README.md                  # Ini file
```

---

## 🚀 Deployment

### Development vs Production

| Aspect | Dev | Prod |
|--------|-----|------|
| Database | SQLite | PostgreSQL |
| Debug | True | False |
| CORS | All origins | Specific domains |
| SSL | No | Yes |
| Rate Limit | None | Implement |

### Deploy ke Heroku

```bash
# Install Heroku CLI
# Login
heroku login

# Create app
heroku create your-app-name

# Set environment
heroku config:set OPENAI_API_KEY=xxx PINECONE_API_KEY=xxx

# Deploy
git push heroku main
```

### Deploy ke Railway/Render

1. Push repo ke GitHub
2. Connect GitHub repo di Railway/Render
3. Set environment variables
4. Deploy!

---

## 📊 Performance Tips

1. **Batch upload**: Upload multiple documents sekaligus kalau bisa
2. **Optimize chunk size**: Default 500 chars, adjust untuk dokumen besar
3. **Cache results**: Simpan query populer untuk response lebih cepat
4. **Monitor costs**: Track OpenAI API usage untuk cost control

---

## 🔒 Security Best Practices

- ✅ Jangan commit `.env` - tambah ke `.gitignore`
- ✅ Rotate API keys secara berkala
- ✅ Gunakan environment variables, bukan hardcoded values
- ✅ Enable CORS hanya untuk trusted domains
- ✅ Implement rate limiting di production
- ✅ Use HTTPS di production

---

## 📖 Dokumentasi Lengkap

- **Backend API**: http://localhost:8000/docs (swagger)
- **OpenAI Docs**: https://platform.openai.com/docs
- **Pinecone Docs**: https://docs.pinecone.io/
- **LangChain**: https://python.langchain.com/
- **FastAPI**: https://fastapi.tiangolo.com/
- **React**: https://react.dev/

---

## 🔄 Development Workflow

```bash
# Terminal 1 - Backend
cd backend
.venv\Scripts\activate
python app.py

# Terminal 2 - Frontend  
cd frontend
npm run dev

# Terminal 3 - Optional: Watch for changes
npm run build:css
```

---

## 📝 Kontribusi

Contributions welcome! Silakan:

1. Fork repo
2. Buat feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push ke branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

---

## 📄 License

MIT License - Gratis untuk digunakan & dimodifikasi

---

## ❓ FAQ

**Q: Berapa biaya untuk menjalankan sistem ini?**
A: Tergantung usage OpenAI & Pinecone. Estimate: $5-50/bulan untuk production.

**Q: Bisa menggunakan database selain PostgreSQL?**
A: Ya, SQLAlchemy support MySQL, MariaDB, Oracle, dll. Ubah `DATABASE_URL` saja.

**Q: Bagaimana dengan document yang sangat panjang?**
A: Sistem otomatis chunk jadi bagian 500-char. Adjust di `document_processor.py` jika perlu.

**Q: Support multiple languages?**
A: Ya, OpenAI embeddings & GPT support 100+ languages. Frontend bisa di-translate.

---

## 👥 Hubungi

Punya pertanyaan? Buka issue di repository atau lihat dokumentasi API di `/docs`.

<div align="center">

**Made with ❤️ by [Your Name]**

[![GitHub](https://img.shields.io/badge/GitHub-000000?style=flat&logo=github)](https://github.com)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=flat&logo=linkedin)](https://linkedin.com)
[![Email](https://img.shields.io/badge/Email-D14836?style=flat&logo=gmail)](mailto:your-email@gmail.com)

</div>
