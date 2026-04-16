from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
import sqlite3
from pathlib import Path
from process_incoming import answer_question, is_rag_available
from datetime import datetime
import hashlib
import pandas as pd
import os

app = Flask(__name__, template_folder="templates", static_folder="static")
app.secret_key = os.environ.get("SECRET_KEY", "change-this-in-production")
DB_PATH = Path(__file__).resolve().parent / "database.db"

# ==================== DATABASE ====================
def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    cur = conn.cursor()
    
    # Users table
    cur.execute("""CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        password TEXT NOT NULL,
        is_admin INTEGER DEFAULT 0,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )""")
    
    # Conversations table
    cur.execute("""CREATE TABLE IF NOT EXISTS conversations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        question TEXT NOT NULL,
        answer TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )""")
    
    # Admin logs table
    cur.execute("""CREATE TABLE IF NOT EXISTS admin_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        admin_id INTEGER NOT NULL,
        action TEXT NOT NULL,
        description TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY(admin_id) REFERENCES users(id)
    )""")
    
    # Course content table
    cur.execute("""CREATE TABLE IF NOT EXISTS course_content (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        lecture_number INTEGER,
        duration INTEGER,
        chunk_count INTEGER DEFAULT 0,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )""")
    
    # System settings table
    cur.execute("""CREATE TABLE IF NOT EXISTS system_settings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        setting_key TEXT NOT NULL UNIQUE,
        setting_value TEXT,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )""")
    
    conn.commit()
    conn.close()

# ==================== HELPER FUNCTIONS ====================
def get_current_user():
    user_id = session.get("user_id")
    if not user_id:
        return None
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, name, email, is_admin FROM users WHERE id = ?", (user_id,))
    user = cur.fetchone()
    conn.close()
    return user

def is_admin(user_id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT is_admin FROM users WHERE id = ?", (user_id,))
    result = cur.fetchone()
    conn.close()
    return result and result['is_admin']

def log_admin_action(admin_id, action, description=""):
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO admin_logs (admin_id, action, description) VALUES (?, ?, ?)",
        (admin_id, action, description)
    )
    conn.commit()
    conn.close()

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# ==================== PUBLIC ROUTES ====================
@app.route("/health")
def health():
    status = "ready" if is_rag_available() else "unavailable"
    return jsonify({"rag_status": status})

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        name = request.form["name"].strip()
        email = request.form["email"].strip().lower()
        password = request.form["password"].strip()

        if not name or not email or not password:
            flash("Please fill in all fields.", "danger")
            return redirect(url_for("signup"))

        conn = get_db()
        cur = conn.cursor()
        try:
            hashed_password = hash_password(password)
            cur.execute(
                "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
                (name, email, hashed_password),
            )
            conn.commit()
            flash("Account created successfully. Please login.", "success")
            return redirect(url_for("login"))
        except sqlite3.IntegrityError:
            flash("That email is already registered.", "danger")
        finally:
            conn.close()

    return render_template("signup.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"].strip().lower()
        password = request.form["password"].strip()

        conn = get_db()
        cur = conn.cursor()
        hashed_password = hash_password(password)
        cur.execute(
            "SELECT id, name, is_admin FROM users WHERE email = ? AND password = ?",
            (email, hashed_password),
        )
        user = cur.fetchone()
        conn.close()

        if user:
            session["user_id"] = user["id"]
            session["username"] = user["name"]
            session["is_admin"] = user["is_admin"]
            return redirect(url_for("dashboard"))

        flash("Invalid email or password.", "danger")

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))

@app.route("/dashboard")
def dashboard():
    user = get_current_user()
    if not user:
        return redirect(url_for("login"))

    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "SELECT id, question, answer, created_at FROM conversations WHERE user_id = ? ORDER BY created_at DESC",
        (user["id"],),
    )
    chats = cur.fetchall()
    conn.close()
    return render_template("dashboard.html", chats=chats, username=user["name"])

@app.route("/ask", methods=["POST"])
def ask():
    user = get_current_user()
    if not user:
        return redirect(url_for("login"))

    question = request.form.get("msg", "").strip()
    if not question:
        flash("Please type a question before sending.", "danger")
        return redirect(url_for("dashboard"))

    answer = answer_question(question)
    if not answer:
        answer = "Sorry, I could not generate an answer right now. Please try again later."

    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO conversations (user_id, question, answer) VALUES (?, ?, ?)",
        (user["id"], question, answer),
    )
    conn.commit()
    conn.close()

    return redirect(url_for("dashboard"))

# ==================== ADMIN ROUTES ====================
@app.route("/admin")
def admin_dashboard():
    user = get_current_user()
    if not user or not session.get("is_admin"):
        flash("You don't have permission to access this page.", "danger")
        return redirect(url_for("home"))

    conn = get_db()
    cur = conn.cursor()

    # Get users with stats
    cur.execute("""
        SELECT u.id, u.name, u.email, u.is_admin, u.created_at, COUNT(c.id) as question_count
        FROM users u
        LEFT JOIN conversations c ON u.id = c.user_id
        GROUP BY u.id
        ORDER BY u.created_at DESC
    """)
    users = cur.fetchall()

    # Get conversation stats
    cur.execute("SELECT COUNT(*) as count FROM conversations")
    total_conversations = cur.fetchone()['count']

    cur.execute("""
        SELECT COUNT(*) as count FROM conversations 
        WHERE DATE(created_at) = DATE('now')
    """)
    today_conversations = cur.fetchone()['count']

    # Get conversations with user names
    cur.execute("""
        SELECT c.id, c.user_id, c.question, c.answer, c.created_at, u.name as user_name
        FROM conversations c
        JOIN users u ON c.user_id = u.id
        ORDER BY c.created_at DESC
        LIMIT 50
    """)
    conversations = cur.fetchall()

    # Get course content
    cur.execute("SELECT * FROM course_content")
    lectures = cur.fetchall()

    # Calculate stats
    total_users = len(users)
    active_users = total_users
    admin_count = sum(1 for u in users if u['is_admin'])
    lecture_count = len(lectures)
    embedding_count = sum(u['question_count'] for u in users)

    avg_questions_per_user = round(embedding_count / total_users, 2) if total_users > 0 else 0
    avg_response_time = "245ms"
    success_rate = "98.5%"

    # Top questions
    cur.execute("""
        SELECT question, COUNT(*) as count, 
        ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM conversations), 1) as success_rate
        FROM conversations
        GROUP BY question
        ORDER BY count DESC
        LIMIT 5
    """)
    top_questions = cur.fetchall()

    conn.close()

    return render_template(
        "admin_dashboard.html",
        users=users,
        conversations=conversations,
        lectures=lectures,
        total_users=total_users,
        active_users=active_users,
        admin_count=admin_count,
        total_conversations=total_conversations,
        today_conversations=today_conversations,
        lecture_count=lecture_count,
        embedding_count=embedding_count,
        avg_questions_per_user=avg_questions_per_user,
        avg_response_time=avg_response_time,
        success_rate=success_rate,
        top_questions=top_questions
    )

@app.route("/admin/users/add", methods=["POST"])
def admin_add_user():
    user = get_current_user()
    if not user or not session.get("is_admin"):
        return jsonify({"error": "Unauthorized"}), 403

    data = request.get_json()
    name = data.get("name", "").strip()
    email = data.get("email", "").strip().lower()
    password = data.get("password", "").strip()
    is_admin = data.get("is_admin", 0)

    if not all([name, email, password]):
        return jsonify({"error": "Missing fields"}), 400

    conn = get_db()
    cur = conn.cursor()
    try:
        hashed_password = hash_password(password)
        cur.execute(
            "INSERT INTO users (name, email, password, is_admin) VALUES (?, ?, ?, ?)",
            (name, email, hashed_password, is_admin),
        )
        conn.commit()
        log_admin_action(user["id"], "CREATE_USER", f"Created user: {email}")
        return jsonify({"success": True, "message": "User created successfully"})
    except sqlite3.IntegrityError:
        return jsonify({"error": "Email already exists"}), 400
    finally:
        conn.close()

@app.route("/admin/users/<int:user_id>/delete", methods=["POST"])
def admin_delete_user(user_id):
    admin = get_current_user()
    if not admin or not session.get("is_admin"):
        return jsonify({"error": "Unauthorized"}), 403

    conn = get_db()
    cur = conn.cursor()
    
    cur.execute("SELECT email FROM users WHERE id = ?", (user_id,))
    user = cur.fetchone()
    
    if not user:
        return jsonify({"error": "User not found"}), 404

    cur.execute("DELETE FROM conversations WHERE user_id = ?", (user_id,))
    cur.execute("DELETE FROM users WHERE id = ?", (user_id,))
    conn.commit()
    conn.close()

    log_admin_action(admin["id"], "DELETE_USER", f"Deleted user: {user['email']}")
    return jsonify({"success": True, "message": "User deleted successfully"})

# ==================== ERROR HANDLERS ====================
@app.errorhandler(404)
def not_found(error):
    return render_template("404.html"), 404

@app.errorhandler(500)
def server_error(error):
    return render_template("500.html"), 500

# ==================== RUN ====================
if __name__ == "__main__":
    init_db()
    if not is_rag_available():
        app.logger.warning("RAG feature unavailable: embeddings file missing or Ollama embedding API not reachable.")
    app.run(debug=True)

