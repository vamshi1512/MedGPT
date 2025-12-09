from flask import Blueprint, request, jsonify
from sqlalchemy.orm import Session
from passlib.hash import bcrypt
import jwt
from datetime import datetime, timedelta
from functools import wraps

from config import Config
from db import SessionLocal
from models import User

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

def create_token(user_id: int, role: str):
    payload = {
        "sub": user_id,
        "role": role,
        "exp": datetime.utcnow() + timedelta(hours=8),
    }
    return jwt.encode(payload, Config.SECRET_KEY, algorithm="HS256")

def decode_token(token: str):
    return jwt.decode(token, Config.SECRET_KEY, algorithms=["HS256"])

def login_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        from flask import g

        auth_header = request.headers.get("Authorization", "")
        if not auth_header.startswith("Bearer "):
            return jsonify({"error": "Missing or invalid token"}), 401
        token = auth_header.split(" ")[1]
        try:
            payload = decode_token(token)
            g.user_id = payload["sub"]
            g.user_role = payload["role"]
        except Exception:
            return jsonify({"error": "Invalid or expired token"}), 401
        return f(*args, **kwargs)
    return wrapper

@auth_bp.route("/register", methods=["POST"])
def register():
    db: Session = SessionLocal()
    data = request.json or {}
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "Email and password required"}), 400

    if db.query(User).filter(User.email == email).first():
        return jsonify({"error": "User already exists"}), 400

    user = User(
        email=email,
        password_hash=bcrypt.hash(password),
        role="clinician"
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    token = create_token(user.id, user.role)
    return jsonify({"token": token})

@auth_bp.route("/login", methods=["POST"])
def login():
    db: Session = SessionLocal()
    data = request.json or {}
    email = data.get("email")
    password = data.get("password")

    user = db.query(User).filter(User.email == email).first()
    if not user or not bcrypt.verify(password, user.password_hash):
        return jsonify({"error": "Invalid credentials"}), 401

    token = create_token(user.id, user.role)
    return jsonify({"token": token})
