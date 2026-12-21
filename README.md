# Tugas Pertemuan 13 — Backend REST API & Swagger UI (OpenAPI 3.0)

Proyek backend modular berbasis Flask dengan autentikasi JWT (RBAC), CORS, dan dokumentasi interaktif Flasgger Swagger UI (OpenAPI 3.0.2).

## Cara Menjalankan
1. Install library:
   `pip install flask flask-sqlalchemy flask-jwt-extended flask-limiter flask-cors flasgger python-dotenv werkzeug`
2. Jalankan server:
   `python run.py`
3. Buka Swagger UI di: `http://127.0.0.1:5000/apidocs/`

## Akun Default
- Admin: `admin` / `admin123`
- User: `mahasiswa1` / `user123`

## Bukti Pengujian
1. **Daftar Endpoint Swagger UI (`/apidocs/`)**
   [screenshots/swagger-tags.png]
2. **Modal Authorize Bearer JWT**
   [![alt text](image.png)/swagger-authorize.png]
3. **Hasil Execute Endpoint (200 / 201)**
   [screenshots/swagger-execute.png]