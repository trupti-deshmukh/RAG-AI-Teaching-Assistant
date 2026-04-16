## 🚀 QUICK REFERENCE GUIDE

### ⚡ 5-Minute Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Start Ollama (new terminal)
ollama serve

# 3. Pull models (new terminal)
ollama pull nomic-embed-text
ollama pull llama3.2

# 4. Run Flask app
python main.py

# 5. Open browser
http://localhost:5000
```

---

## 👤 Users & Admin

### Default Admin Credentials
```
Email: admin@example.com
Password: admin123
```

### Create First Admin (Python)
```python
from main import get_db, hash_password
conn = get_db()
cur = conn.cursor()
cur.execute("INSERT INTO users (name, email, password, is_admin) VALUES (?, ?, ?, ?)",
    ("Admin", "admin@example.com", hash_password("admin123"), 1))
conn.commit()
```

---

## 🔗 Important URLs

| URL | Purpose |
|-----|---------|
| `http://localhost:5000/` | Home page |
| `http://localhost:5000/signup` | Register |
| `http://localhost:5000/login` | Login |
| `http://localhost:5000/dashboard` | Chat |
| `http://localhost:5000/admin` | Admin panel |
| `http://localhost:5000/health` | API health |

---

## 📂 Key Files to Know

| File | Purpose | Modify? |
|------|---------|---------|
| `main.py` | Flask app | Yes (routes) |
| `process_incoming.py` | RAG logic | No |
| `config.py` | Settings | Yes (config) |
| `templates/*.html` | Pages | Yes (UI) |
| `static/css/style.css` | Styling | Yes (design) |
| `static/js/main.js` | JavaScript | Yes (behavior) |
| `database.db` | Data | NO! |

---

## ⚙️ Configuration Cheat Sheet

### In `main.py`:
```python
app.secret_key = "your-secret-key"
DB_PATH = Path(...) / "database.db"
```

### In `process_incoming.py`:
```python
EMBEDDING_PATH = Path(...) / 'embeddings.joblib'
("http://localhost:11434/api/")
"model": "nomic-embed-text"
"model": "llama3.2"
```

---

## 🗄️ Database Quick Access

### Reset Database
```bash
rm database.db
python main.py  # Recreates it
```

### Query Database
```bash
# Open SQLite
sqlite3 database.db

# Useful queries
.tables                          # List tables
SELECT * FROM users;             # All users
SELECT * FROM conversations;     # All conversations
SELECT COUNT(*) FROM users;      # User count
SELECT COUNT(*) FROM conversations WHERE DATE(created_at) = DATE('now');
```

---

## 🔑 Admin Panel Tabs

| Tab | What It Does |
|-----|--------------|
| 👥 Users | Manage user accounts |
| 💬 Conversations | View Q&A logs |
| 📚 Content | Manage lectures |
| ⚙️ Settings | Configure system |
| 📊 Analytics | View statistics |

---

## 🆘 Troubleshooting Quick Fixes

### Issue: "Connection refused" (Ollama)
```bash
# Check if running
ollama serve &
ollama pull nomic-embed-text
ollama pull llama3.2
```

### Issue: "No module named flask"
```bash
pip install flask
# Or
pip install -r requirements.txt
```

### Issue: "Table doesn't exist"
```bash
# Delete and recreate database
rm database.db
python main.py
```

### Issue: "Templates not found"
```
Make sure structure is:
Project/
├── main.py
└── templates/
    ├── base.html
    ├── index.html
    └── ...
```

### Issue: "Static files missing"
```
Make sure structure is:
Project/
├── main.py
└── static/
    ├── css/style.css
    └── js/main.js
```

---

## 📱 Page Structure

```
Home (/)
├── Hero Section
├── Features (6 cards)
├── How It Works (4 steps)
└── Call to Action

Login (/login)
├── Email input
├── Password input
├── Remember me
└── Signup link

Dashboard (/dashboard)
├── Chat messages
│   ├── User questions
│   └── AI answers
├── Message input
└── Sidebar
    ├── Stats
    ├── Tips
    └── Recent topics

Admin (/admin)
├── Users Tab
│   ├── Stats
│   └── User table
├── Conversations Tab
│   ├── Stats
│   └── Conversations table
├── Content Tab
│   └── Lecture cards
├── Settings Tab
│   ├── Ollama config
│   ├── Security
│   └── Notifications
└── Analytics Tab
    ├── Stats
    ├── Charts
    └── Top questions
```

---

## 🎯 Common Tasks

### Change App Title
```html
<!-- templates/index.html, dashboard.html, etc -->
<title>My App Name</title>
```

### Change Colors
```css
/* static/css/style.css */
:root {
    --primary-color: #YOUR_COLOR;
    --secondary-color: #YOUR_COLOR;
}
```

### Add New Route
```python
# main.py
@app.route("/newpage")
def newpage():
    return render_template("newpage.html")
```

### Add New Database Table
```python
# In init_db() function
cur.execute("""CREATE TABLE IF NOT EXISTS new_table (
    id INTEGER PRIMARY KEY,
    ...
)""")
```

### Change Password Hashing
```python
# Replace hashlib with bcrypt
pip install bcrypt
from bcrypt import hashpw, gensalt
password = hashpw(password.encode(), gensalt())
```

---

## 🔒 Security Checklist

- [ ] Change `app.secret_key`
- [ ] Set `SESSION_COOKIE_SECURE = True` (with HTTPS)
- [ ] Use bcrypt instead of SHA256
- [ ] Enable email verification
- [ ] Setup HTTPS certificate
- [ ] Add rate limiting
- [ ] Implement CORS if needed
- [ ] Review SQL queries
- [ ] Validate all inputs
- [ ] Setup backups

---

## 📊 Important Statistics Queries

```sql
-- Total users
SELECT COUNT(*) FROM users;

-- Total conversations
SELECT COUNT(*) FROM conversations;

-- Conversations today
SELECT COUNT(*) FROM conversations WHERE DATE(created_at) = DATE('now');

-- Questions per user
SELECT user_id, COUNT(*) FROM conversations GROUP BY user_id;

-- User info with question count
SELECT u.name, u.email, COUNT(c.id) as questions
FROM users u
LEFT JOIN conversations c ON u.id = c.user_id
GROUP BY u.id;

-- Admin users
SELECT * FROM users WHERE is_admin = 1;

-- Admin actions log
SELECT * FROM admin_logs ORDER BY created_at DESC;
```

---

## 🔄 Database Backup

```bash
# Backup database
cp database.db database.db.backup

# Backup with timestamp
cp database.db database.db.$(date +%Y%m%d_%H%M%S).backup

# Restore backup
cp database.db.backup database.db
```

---

## 📝 Environment Variables Template

```bash
# Create .env file
FLASK_ENV=development
FLASK_DEBUG=1
SECRET_KEY=your-super-secret-key

OLLAMA_API_URL=http://localhost:11434
EMBEDDING_MODEL=nomic-embed-text
LLM_MODEL=llama3.2

ADMIN_EMAIL=admin@example.com
ADMIN_NAME=Administrator

LOG_LEVEL=INFO
```

---

## 🎓 Learning Path

1. **Understand Structure** - Read README.md
2. **Setup System** - Follow SETUP_GUIDE.md
3. **Know Database** - Review DATABASE_SCHEMA.md
4. **Admin Basics** - Read ADMIN_GUIDE.md
5. **Customize** - Modify templates/config
6. **Deploy** - Setup production environment
7. **Monitor** - Watch analytics and logs

---

## ✅ Pre-Launch Checklist

### Security
- [ ] Changed secret key
- [ ] Updated database password (if using remote DB)
- [ ] Configured HTTPS
- [ ] Set up backups
- [ ] Reviewed security settings

### Functionality
- [ ] Signup works
- [ ] Login works
- [ ] Questions work
- [ ] Admin panel works
- [ ] All pages load

### Performance
- [ ] Database optimized
- [ ] Images optimized
- [ ] CSS/JS minified (optional)
- [ ] Cache configured
- [ ] Load tested

### Documentation
- [ ] Updated README
- [ ] Created deployment docs
- [ ] Listed custom changes
- [ ] Contact info added
- [ ] Troubleshooting guide

---

## 🆘 Getting Help

1. **Check Documentation**
   - README.md - Overview
   - SETUP_GUIDE.md - Installation
   - DATABASE_SCHEMA.md - Data
   - ADMIN_GUIDE.md - Admin panel

2. **Error in Console?**
   - Read full error message
   - Check file paths
   - Verify configuration
   - Check logs

3. **Code Issues?**
   - Check syntax in main.py
   - Verify template structure
   - Test SQL queries
   - Check browser console

---

## 📞 Support Resources

- **Flask Docs**: https://flask.palletsprojects.com/
- **SQLite Docs**: https://www.sqlite.org/docs.html
- **Ollama Docs**: https://github.com/ollama/ollama/wiki
- **Python Docs**: https://docs.python.org/3/

---

## 🎉 You're Ready!

Your complete RAG AI Teaching Assistant is ready to use.

**Questions? Check the docs! 📚**

Last updated: 2024
