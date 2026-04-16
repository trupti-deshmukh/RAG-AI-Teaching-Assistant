# Sigma AI Teaching Assistant - Complete Setup Guide

## 📋 Overview
This is a complete RAG (Retrieval-Augmented Generation) AI Teaching Assistant built with Flask, SQLite, and Ollama. It includes user authentication, a chat interface, and a comprehensive admin panel.

## 🎯 Core Components

### Backend (main.py)
- **Flask Application**: Web server with routing
- **SQLite Database**: User data, conversations, logs
- **Authentication**: Login/Signup with password hashing
- **Admin Panel**: Full control over users and content

### Frontend
- **Responsive HTML/CSS**: Works on desktop and mobile
- **Interactive Dashboard**: Real-time chat interface
- **Admin Interface**: Manage users, analytics, settings

### Database (SQLite)
- **users**: User accounts with admin roles
- **conversations**: Q&A history with timestamps
- **admin_logs**: Track all admin actions
- **course_content**: Lecture management
- **system_settings**: Configuration storage

## 🚀 Quick Start

### 1. Prerequisites
```bash
# Python 3.8+
python --version

# Install Flask
pip install flask

# Ensure Ollama is running
ollama serve
```

### 2. Directory Structure
```
Project/
├── main.py                          # Main Flask app
├── process_incoming.py              # RAG logic
├── database.db                      # SQLite (auto-created)
├── templates/
│   ├── base.html                   # Base layout
│   ├── index.html                  # Home page
│   ├── login.html                  # Login form
│   ├── signup.html                 # Registration form
│   ├── dashboard.html              # Chat interface
│   ├── admin_dashboard.html        # Admin panel
│   ├── 404.html                    # Error pages
│   └── 500.html
└── static/
    ├── css/style.css               # Styles
    └── js/main.js                  # JavaScript
```

### 3. Run Application
```bash
python main.py
```
Visit: `http://localhost:5000`

### 4. Create Admin Account (First Time)
```bash
python
>>> from main import get_db, hash_password
>>> conn = get_db()
>>> cur = conn.cursor()
>>> cur.execute("INSERT INTO users (name, email, password, is_admin) VALUES (?, ?, ?, ?)",
...     ("Admin", "admin@example.com", hash_password("admin123"), 1))
>>> conn.commit()
>>> conn.close()
```

## 🔏 User Accounts

### Default Credentials (Create First!)
- **Email**: admin@example.com
- **Password**: admin123
- **Role**: Admin

### User Types
1. **Regular User**: Can ask questions, view history
2. **Admin**: Full system access, manage users, view analytics

## 💾 Database Schema

### Users Table
```
id (Primary Key)
name (Text)
email (Text, Unique)
password (Text, Hashed)
is_admin (0=User, 1=Admin)
created_at (Timestamp)
updated_at (Timestamp)
```

### Conversations Table
```
id (Primary Key)
user_id (Foreign Key → users)
question (Text)
answer (Text)
created_at (Timestamp)
```

## 🎨 Frontend Pages

### Public Pages
- **Home** (`/`): Landing page with features
- **Login** (`/login`): User login
- **Signup** (`/signup`): New account creation

### User Pages
- **Dashboard** (`/dashboard`): Chat interface with history
  - Real-time question/answer display
  - Auto-scrolling chat
  - Question statistics

### Admin Pages
- **Admin Dashboard** (`/admin`): Full admin panel with tabs
  - **Users Tab**: Manage users (add, edit, delete)
  - **Conversations Tab**: View and export Q&A data
  - **Content Tab**: Manage course lectures
  - **Settings Tab**: System configuration
  - **Analytics Tab**: Usage statistics and charts

## 🔧 Admin Features

### User Management
- ✅ View all users with stats
- ✅ Add new users
- ✅ Edit user information
- ✅ Delete users
- ✅ Toggle admin status
- ✅ View user activity

### Analytics
- 📊 Total users and admins
- 📈 Conversations statistics
- 🎓 Course content management
- 📉 Top questions and trends
- ⏱️ Response time metrics
- ✅ Success rate tracking

### Data Management
- 💾 Export conversations to CSV
- 🔍 Search and filter data
- 📋 View detailed logs
- ⚙️ System configuration
- 📝 Admin action logging

### Settings
- 🔐 Security settings
- 🔑 API configuration
- 📧 Email notifications
- 🎯 System preferences

## 🔒 Security Features

### Implemented
- ✅ User authentication with password hashing
- ✅ Session management
- ✅ Admin authorization checks
- ✅ SQL injection prevention (parameterized queries)
- ✅ Admin action logging
- ✅ Email uniqueness validation

### Recommended for Production
- 🔐 Use bcrypt for password hashing
- 🔑 Implement HTTPS/SSL
- 🔄 Add CSRF protection
- 📧 Email verification
- 🚫 Rate limiting
- 🛡️ Input sanitization
- 📊 Audit logging
- 🔐 Secrets management

## 🌐 API Routes

### Authentication
```
GET  /          Home page
GET  /signup    Signup form
POST /signup    Create account
GET  /login     Login form
POST /login     Authenticate user
GET  /logout    End session
```

### User Features
```
GET  /dashboard      View chat history
POST /ask            Submit question to AI
GET  /health         Check RAG status
```

### Admin Only
```
GET  /admin                    Admin dashboard
POST /admin/users/add          Add new user
POST /admin/users/<id>/delete  Remove user
```

## 🤖 RAG Integration

### How It Works
1. User asks a question
2. `process_incoming.py` retrieves relevant course content
3. Question + relevant content sent to Ollama LLM
4. AI generates contextual answer with video references
5. Answer stored in database with timestamp

### Required Configurations
```python
# In process_incoming.py
EMBEDDING_MODEL = "nomic-embed-text"
LLM_MODEL = "llama3.2"
OLLAMA_API = "http://localhost:11434"
```

### Embeddings File
- Location: `embeddings.joblib`
- Format: Pandas DataFrame with embedding vectors
- Created by: `preprocess.py`

## 📱 Responsive Design

### Desktop
- Full-width layout
- Multi-column layouts
- Optimized for large screens

### Tablet
- Adjusted spacing
- Touch-friendly buttons
- Single column for chat

### Mobile
- Stack all elements
- Large touch targets
- Portrait optimization
- 100% width components

## 🎯 Key Pages Features

### Home Page
- Hero section with CTA
- Feature cards (6 features)
- How it works section
- Call-to-action buttons

### Login/Signup
- Clean form design
- Password visibility toggle
- Remember me option
- Form validation
- Error messaging

### Dashboard
- Chat message display
- Question/answer separation
- Auto-scroll on new messages
- Sidebar with stats
- Quick tips section
- Recent topics list

### Admin Dashboard
- Tabbed interface
- Real-time statistics
- Data tables with actions
- Filter and search
- Modal dialogs
- Chart placeholders
- Responsive tables

## 🛠️ Customization

### Change Colors
Edit `static/css/style.css`:
```css
:root {
    --primary-color: #667eea;
    --secondary-color: #764ba2;
    /* ... more colors */
}
```

### Modify Text/Labels
Edit template files in `templates/`

### Add New Admin Features
1. Add database table (if needed)
2. Create route in `main.py`
3. Add admin function
4. Update admin dashboard HTML

## 🐛 Troubleshooting

### Database Issues
```bash
# Reset database
rm database.db
python main.py  # Recreates on startup
```

### Ollama Connection
```bash
# Check if Ollama is running
curl http://localhost:11434/api/tags

# Ensure models are installed
ollama pull nomic-embed-text
ollama pull llama3.2
```

### Session Issues
- Clear browser cookies
- Logout and login again
- Check `app.secret_key`

### Template Errors
- Verify Flask folder structure
- Ensure correct file paths
- Check template syntax

## 📚 File Descriptions

| File | Purpose |
|------|---------|
| `main.py` | Flask app with all routes |
| `process_incoming.py` | RAG logic and Ollama integration |
| `base.html` | Base template with navbar/footer |
| `admin_dashboard.html` | Admin panel interface |
| `dashboard.html` | User chat interface |
| `style.css` | All styling |
| `main.js` | Client-side JavaScript |
| `DATABASE_SCHEMA.md` | Database documentation |

## 🚀 Deployment Tips

1. **Use environment variables** for secrets
2. **Enable HTTPS** for production
3. **Use Gunicorn** or similar WSGI server
4. **Configure CORS** if needed
5. **Set up logging** for debugging
6. **Implement caching** for performance
7. **Use CDN** for static files
8. **Database backups** regularly
9. **Monitor system** health
10. **Rate limit** user requests

## 🎓 Learning Resources

- Flask: https://flask.palletsprojects.com/
- SQLite: https://www.sqlite.org/
- Ollama: https://ollama.ai/
- RAG: https://en.wikipedia.org/wiki/Retrieval-augmented_generation

## 📞 Support

For issues or questions:
1. Check the troubleshooting section
2. Review Flask documentation
3. Check Ollama logs
4. Verify database integrity

## 📄 License

This project is provided as-is for educational purposes.

---

Built with ❤️ using Flask, SQLite, and Ollama RAG Technology
