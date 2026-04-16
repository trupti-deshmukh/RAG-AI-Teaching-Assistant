# Sigma AI Teaching Assistant - Configuration File

import os
from pathlib import Path

# Application Settings
DEBUG = True
DEVELOPMENT = True
SECRET_KEY = os.environ.get('SECRET_KEY', 'change-this-secret-key')

# Database
DATABASE_PATH = Path(__file__).resolve().parent / "database.db"
DATABASE_URL = f"sqlite:///{DATABASE_PATH}"

# Session
PERMANENT_SESSION_LIFETIME = 86400 * 7  # 7 days
SESSION_COOKIE_SECURE = False  # Set to True in production with HTTPS
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = 'Lax'

# Ollama Configuration
OLLAMA_API_URL = os.environ.get('OLLAMA_API_URL', 'http://localhost:11434')
EMBEDDING_MODEL = os.environ.get('EMBEDDING_MODEL', 'nomic-embed-text')
LLM_MODEL = os.environ.get('LLM_MODEL', 'llama3.2')
EMBEDDINGS_FILE = Path(__file__).resolve().parent / 'embeddings.joblib'

# RAG Configuration
RAG_TOP_K = 5  # Number of top results to retrieve
RAG_THRESHOLD = 0.5  # Similarity threshold

# Security
PASSWORD_HASH_METHOD = 'sha256'  # Use 'bcrypt' in production
ALLOWED_EXTENSIONS = {'txt', 'json', 'pdf', 'mp3', 'mp4'}
MAX_CONTENT_LENGTH = 50 * 1024 * 1024  # 50MB max upload

# Email Configuration (for future notifications)
MAIL_SERVER = os.environ.get('MAIL_SERVER')
MAIL_PORT = int(os.environ.get('MAIL_PORT', 587))
MAIL_USE_TLS = os.environ.get('MAIL_USE_TLS', True)
MAIL_USERNAME = os.environ.get('MAIL_USERNAME')
MAIL_PASSWORD = os.environ.get('MAIL_PASSWORD')

# Admin Settings
ADMIN_EMAIL = os.environ.get('ADMIN_EMAIL', 'admin@example.com')
ADMIN_NAME = os.environ.get('ADMIN_NAME', 'Administrator')

# Pagination
ITEMS_PER_PAGE = 20
CONVERSATIONS_PER_PAGE = 50

# Logging
LOG_LEVEL = os.environ.get('LOG_LEVEL', 'INFO')
LOG_FILE = Path(__file__).resolve().parent / 'logs' / 'app.log'

# Feature Flags
ENABLE_REGISTRATION = True
ENABLE_EMAIL_VERIFICATION = False
ENABLE_PASSWORD_RESET = False

# Cache Configuration
CACHE_TYPE = 'simple'
CACHE_DEFAULT_TIMEOUT = 300

# Production Settings (override with environment variables)
if not DEBUG:
    SESSION_COOKIE_SECURE = True
    PASSWORD_HASH_METHOD = 'bcrypt'
