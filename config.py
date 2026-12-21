import os
from datetime import timedelta
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'stikom-bwi-flask-session-secret-key-2026-aman')
    JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY', 'stikom-bwi-jwt-signing-secret-key-2026-min32chars')
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=2)

    # Default SQLite agar langsung jalan tanpa setup MySQL.
    # Jika ingin pindah ke MySQL, isi DATABASE_URL di .env atau ganti baris ini menjadi:
    # 'mysql+pymysql://root:@localhost/db_backend_stikom'
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL', 'sqlite:///db_backend_stikom.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    SWAGGER = {
        "title": "STIKOM Backend Modular REST API",
        "uiversion": 3,
        "openapi": "3.0.2",
        "specs_route": "/apidocs/",
        "info": {
            "title": "STIKOM Backend Modular REST API",
            "version": "1.0.0",
            "description": "Dokumentasi interaktif OpenAPI 3.0 dengan JWT BearerAuth."
        },
        "components": {
            "securitySchemes": {
                "BearerAuth": {
                    "type": "http",
                    "scheme": "bearer",
                    "bearerFormat": "JWT",
                    "description": "Tempel access_token dari /api/v1/auth/login (tanpa kata 'Bearer')."
                }
            }
        }
    }