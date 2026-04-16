# 🎓 RAG-Based AI Teaching Assistant

An AI-powered teaching assistant built with **Retrieval-Augmented Generation (RAG)** that helps students get instant, accurate answers from course video lectures — with exact video references and timestamps.

---

## ✨ Features

- 🤖 **RAG Engine** — Retrieves relevant lecture content before generating answers, minimizing hallucinations
- 🎙️ **Speech-to-Text** — Converts video lectures to searchable text using OpenAI Whisper
- 🗄️ **Vector Search** — Stores lecture embeddings for fast semantic search
- 💬 **Chat Interface** — Clean, responsive web UI for students to ask questions
- 🔐 **Authentication** — User signup/login with session management
- 🛡️ **Admin Panel** — Manage users, view conversations, analytics dashboard
- 📱 **Responsive Design** — Works on desktop, tablet, and mobile

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python, Flask |
| AI / RAG | Ollama (llama3.2), nomic-embed-text |
| Speech-to-Text | OpenAI Whisper |
| Vector Store | scikit-learn + joblib |
| Database | SQLite |
| Frontend | HTML, CSS, JavaScript (Jinja2) |
| Audio/Video | ffmpeg, yt-dlp |

---

## 📂 Project Structure

```
RAG-AI-Teaching-Assistant/
├── main.py                  # Flask app — all routes & auth
├── process_incoming.py      # RAG engine — embedding search + LLM
├── preprocess.py            # Generate embeddings from JSON chunks
├── config.py                # Centralized configuration
├── requirements.txt         # Python dependencies
├── .env.example             # Environment variable template
├── templates/               # HTML pages (Jinja2)
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── signup.html
│   ├── dashboard.html
│   ├── admin_dashboard.html
│   ├── 404.html
│   └── 500.html
├── static/
│   ├── css/style.css
│   └── js/main.js
├── jsons/                   # Lecture transcript chunks
├── mp3_to_json.py           # Transcribe audio → JSON chunks
├── stt.py                   # Speech-to-text using Whisper
├── video_to_audio.py        # Convert MP4 → MP3
└── youtube_loader.py        # Download & transcribe YouTube videos
```

---

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.8+
- [Ollama](https://ollama.ai/) installed and running
- ffmpeg installed

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/RAG-AI-Teaching-Assistant.git
cd RAG-AI-Teaching-Assistant
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Set Up Environment Variables
```bash
cp .env.example .env
# Edit .env and add your SECRET_KEY
```

### 4. Start Ollama & Pull Models
```bash
ollama serve
ollama pull nomic-embed-text
ollama pull llama3.2
```

### 5. Add Your Lecture Data
```bash
python video_to_audio.py   # Convert MP4 → MP3
python mp3_to_json.py      # Transcribe MP3 → JSON chunks
python preprocess.py       # Generate embeddings.joblib
```

### 6. Run the App
```bash
python main.py
# Visit http://localhost:5000
```

### 7. Create Admin Account
```python
python
>>> from main import get_db, hash_password
>>> conn = get_db()
>>> cur = conn.cursor()
>>> cur.execute("INSERT INTO users (name, email, password, is_admin) VALUES (?, ?, ?, ?)",
...     ("Admin", "admin@example.com", hash_password("admin123"), 1))
>>> conn.commit()
```

---

## 🔄 How RAG Works

```
Student Question
      ↓
Convert to embedding vector (nomic-embed-text via Ollama)
      ↓
Cosine similarity search across all lecture embeddings
      ↓
Top 5 most relevant lecture chunks retrieved
      ↓
Chunks + Question sent to LLM (llama3.2)
      ↓
Answer returned with video title + timestamp
```

---

## 📸 Pages

| Page | Route | Description |
|------|-------|-------------|
| Home | `/` | Landing page with features |
| Login | `/login` | User authentication |
| Signup | `/signup` | New account registration |
| Dashboard | `/dashboard` | Student chat interface |
| Admin | `/admin` | Admin control panel |

---

## 🔒 Security Notes

- Passwords hashed with SHA256
- SQL injection prevented via parameterized queries
- Secret key loaded from environment variable
- Use bcrypt + HTTPS for production deployment

---

**Made with ❤️ by Trupti Deshmukh**
