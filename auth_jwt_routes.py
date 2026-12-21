from functools import wraps
from flask import Blueprint, jsonify, request
from flask_jwt_extended import create_access_token, get_jwt
from werkzeug.security import generate_password_hash, check_password_hash
from app.extensions import db
from app.models import User

auth_bp = Blueprint('auth_jwt', __name__, url_prefix='/api/v1/auth')

def role_required(required_role):
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            claims = get_jwt()
            if claims.get('role') != required_role:
                return jsonify({"status": "fail", "message": "Akses ditolak: bukan role " + required_role}), 403
            return fn(*args, **kwargs)
        return wrapper
    return decorator

@auth_bp.route('/register', methods=['POST'])
def register():
    """
    Registrasi akun baru
    ---
    tags:
      - Auth JWT
    requestBody:
      required: true
      content:
        application/json:
          schema:
            type: object
            required: [username, password]
            properties:
              username: {type: string, example: mahasiswa2}
              password: {type: string, example: rahasia123}
              role: {type: string, example: user}
    responses:
      201:
        description: Registrasi berhasil
    """
    data = request.get_json(silent=True) or {}
    username = (data.get('username') or '').strip()
    password = data.get('password') or ''
    role = (data.get('role') or 'user').strip().lower()

    if not username or not password:
        return jsonify({"status": "fail", "message": "Username dan password wajib diisi"}), 400
    if User.query.filter_by(username=username).first():
        return jsonify({"status": "fail", "message": "Username sudah digunakan"}), 409

    user = User(username=username, password_hash=generate_password_hash(password), role=role)
    db.session.add(user)
    db.session.commit()
    return jsonify({"status": "success", "message": "Akun berhasil dibuat", "username": username, "role": role}), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    """
    Login dan dapatkan JWT access_token
    ---
    tags:
      - Auth JWT
    requestBody:
      required: true
      content:
        application/json:
          schema:
            type: object
            required: [username, password]
            properties:
              username: {type: string, example: admin}
              password: {type: string, example: admin123}
    responses:
      200:
        description: Login berhasil
      401:
        description: Kredensial salah
    """
    data = request.get_json(silent=True) or {}
    username = (data.get('username') or '').strip()
    password = data.get('password') or ''

    user = User.query.filter_by(username=username).first()
    if not user or not check_password_hash(user.password_hash, password):
        return jsonify({"status": "fail", "message": "Username atau password salah"}), 401

    token = create_access_token(
        identity=str(user.id),
        additional_claims={"username": user.username, "role": user.role}
    )
    return jsonify({
        "status": "success",
        "access_token": token,
        "username": user.username,
        "role": user.role
    }), 200