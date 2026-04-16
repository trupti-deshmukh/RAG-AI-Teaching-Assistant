# Database Schema and Setup Guide

## Database Tables

### 1. users
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL,
    is_admin INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### 2. conversations
```sql
CREATE TABLE conversations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    question TEXT NOT NULL,
    answer TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(user_id) REFERENCES users(id)
);
```

### 3. admin_logs
```sql
CREATE TABLE admin_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    admin_id INTEGER NOT NULL,
    action TEXT NOT NULL,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(admin_id) REFERENCES users(id)
);
```

### 4. course_content
```sql
CREATE TABLE course_content (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    lecture_number INTEGER,
    duration INTEGER,
    chunk_count INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### 5. system_settings
```sql
CREATE TABLE system_settings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    setting_key TEXT NOT NULL UNIQUE,
    setting_value TEXT,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## Setup Instructions

1. **Install Dependencies**
   ```bash
   pip install flask sqlite3
   ```

2. **Initialize Database**
   The database is automatically initialized when the Flask app starts via the `init_db()` function.

3. **Create First Admin User**
   ```python
   python
   >>> from main import get_db, hash_password
   >>> conn = get_db()
   >>> cur = conn.cursor()
   >>> cur.execute("INSERT INTO users (name, email, password, is_admin) VALUES (?, ?, ?, ?)",
   ...     ("Admin", "admin@example.com", hash_password("admin123"), 1))
   >>> conn.commit()
   >>> conn.close()
   ```

4. **Run the Application**
   ```bash
   python main.py
   ```
   The app will run on `http://localhost:5000`

## Features

### User Features
- Sign up and login
- Ask questions to the RAG AI Assistant
- View conversation history
- Chat interface with auto-scroll
- Responsive design

### Admin Features
- User management (add, edit, delete)
- View all conversations
- Export conversation data
- Manage course content
- System settings and configuration
- Analytics and statistics
- Admin action logging

## File Structure
```
Project/
├── main.py                 # Flask application with routes
├── process_incoming.py     # RAG processing logic
├── templates/
│   ├── base.html          # Base template
│   ├── index.html         # Home page
│   ├── login.html         # Login page
│   ├── signup.html        # Signup page
│   ├── dashboard.html     # User dashboard
│   ├── admin_dashboard.html  # Admin dashboard
│   ├── 404.html           # 404 error page
│   └── 500.html           # 500 error page
├── static/
│   ├── css/
│   │   └── style.css      # Global styles
│   └── js/
│       └── main.js        # Global JavaScript
└── database.db            # SQLite database (auto-created)
```

## Configuration

### Secret Key
Change the `app.secret_key` in `main.py`:
```python
app.secret_key = "your-secret-key-here"
```

### Database Path
Change the `DB_PATH` in `main.py`:
```python
DB_PATH = Path(__file__).resolve().parent / "database.db"
```

### Ollama Configuration
In `process_incoming.py`, configure:
- Embedding API endpoint: `http://localhost:11434/api/embed`
- LLM API endpoint: `http://localhost:11434/api/generate`
- Embedding model: `nomic-embed-text`
- LLM model: `llama3.2`

## Security Notes

⚠️ **Important**: This is a development setup. For production:

1. Use proper password hashing (bcrypt instead of SHA256)
2. Enable HTTPS
3. Use environment variables for secrets
4. Implement CSRF protection
5. Validate and sanitize all user inputs
6. Use proper session management
7. Implement rate limiting
8. Add email verification
9. Implement proper authorization checks
10. Use a production WSGI server (Gunicorn, etc.)

## API Endpoints

### Public Routes
- `GET /` - Home page
- `GET /signup` - Signup page
- `POST /signup` - Create new user
- `GET /login` - Login page
- `POST /login` - User login
- `GET /logout` - User logout
- `GET /health` - Health check

### User Routes (Requires Authentication)
- `GET /dashboard` - User dashboard
- `POST /ask` - Submit question

### Admin Routes (Requires Admin Role)
- `GET /admin` - Admin dashboard
- `POST /admin/users/add` - Add new user
- `POST /admin/users/<id>/delete` - Delete user

## Troubleshooting

### Database Issues
- Delete `database.db` to reset the database
- Check database permissions
- Ensure SQL syntax compatibility

### Ollama Issues
- Ensure Ollama is running on `http://localhost:11434`
- Check embeddings file exists
- Verify model availability

### Session Issues
- Clear browser cookies
- Change the secret key
- Check session storage

## Future Enhancements

- [ ] Email verification
- [ ] Password reset functionality
- [ ] User profile management
- [ ] Advanced search and filtering
- [ ] Real-time notifications
- [ ] File upload support
- [ ] API rate limiting
- [ ] User roles and permissions
- [ ] Audit trails
- [ ] Data export/backup features
