import os
import sqlite3
from flask import Flask, request, jsonify, render_template_string
from werkzeug.security import generate_password_hash, check_password_hash
from flask_wtf.csrf import CSRFProtect
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", os.urandom(32))
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

csrf = CSRFProtect(app)
limiter = Limiter(
    get_remote_address,
    app=app,
    default_limits=["100 per hour"],
    storage_uri="memory://",
)

def get_db():
    conn = sqlite3.connect("securedev.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/login", methods=["POST"])
@limiter.limit("5 per minute")
def login():
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")

    conn = get_db()
    user = conn.execute(
        "SELECT id, username, password_hash FROM users WHERE username = ?",
        (username,),
    ).fetchone()
    conn.close()

    if user and check_password_hash(user["password_hash"], password):
        return jsonify({"status": "ok", "message": "Autenticación exitosa"}), 200
    return jsonify({"status": "error", "message": "Credenciales inválidas"}), 401

@app.route("/search")
def search():
    query = request.args.get("q", "")
    # Escape automático de Jinja2 previene XSS reflejado
    return render_template_string("<h3>Resultados para: {{ q }}</h3>", q=query)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)