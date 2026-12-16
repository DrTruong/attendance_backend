# Cấu trúc dự án FastAPI theo Clean Architecture (Từ `main.py` ban đầu)

## 1. Cây thư mục

```text
attendance_backend/
├── src/
│   ├── domain/                                 # (Chưa cần dùng cho health check thuần kỹ thuật)
│   ├── application/                            
│   │   ├── interfaces/
│   │   │   └── health_checker.py               # Port (Protocol/ABC) kiểm tra kết nối DB
│   │   └── use_cases/
│   │       └── check_health.py                 # Use Case điều phối kiểm tra hệ thống
│   ├── infrastructure/
│   │   ├── config.py                           # Đọc biến môi trường từ .env (Settings)
│   │   └── persistence/
│   │       ├── database.py                     # Khởi tạo engine, SessionLocal, Base, get_db
│   │       └── health_checker.py               # Triển khai SELECT 1 bằng SQLAlchemy
│   └── presentation/
│       ├── api/
│       │   └── v1/
│       │       └── health.py                   # Các route "/" và "/health-db"
│       ├── dependencies.py                     # Nối dependency (Composition Root helper)
│       └── main.py                             # Khởi tạo FastAPI và gắn router
└── .env
```

---

## 2. Cách chạy ứng dụng

Từ thư mục gốc `attendance_backend/` (chứa thư mục `src/` và file `.env`), khởi chạy bằng lệnh:

```bash
uvicorn src.presentation.main:app --host 0.0.0.0 --port 8000 --reload
```

## Quy tắc phụ thuộc (The Dependency Rule)

Mọi phụ thuộc mã nguồn chỉ được phép hướng vào bên trong:

- `presentation/` → `application/` → `domain/`
- `infrastructure/` → `application/` → `domain/`
- `domain/` không import từ bất kỳ tầng nào khác hoặc thư viện hạ tầng (ORM, web framework).
- `application/` không import trực tiếp từ `infrastructure/` hay `presentation/`.
- `presentation/main.py` đóng vai trò **Composition Root**, nơi khởi tạo và tiêm (inject) các implementation từ `infrastructure/` vào các interface định nghĩa ở `application/interfaces/`.