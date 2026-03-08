# FastAPI Boilerplate

A production-ready FastAPI boilerplate with JWT authentication, versioned APIs, full CRUD operations, and best practices built in.

## Features

- ⚡ **FastAPI** with async support and automatic OpenAPI docs
- 🔐 **JWT Authentication** with OAuth2 password flow (login, register, /me)
- 🗄️ **SQLAlchemy 2.0** with declarative models and timestamps
- 📦 **Alembic** database migrations
- 🧩 **Generic CRUDBase** service layer to eliminate boilerplate
- 📁 **Versioned APIs** (v1, v2) for backward compatibility
- 🩺 **Health check** endpoint for container orchestration
- 🌐 **CORS** middleware configured
- 🪵 **Structured logging**
- 🐳 **Docker** multi-stage build with non-root user
- ✅ **Pytest** test suite with in-memory SQLite
- ⚙️ **Pydantic Settings** for env-driven configuration

## Project Structure

```
├── app/
│   ├── main.py              # Application entrypoint
│   ├── apis/
│   │   ├── deps.py           # Dependencies (DB session, auth)
│   │   ├── v1/
│   │   │   ├── api.py        # v1 router
│   │   │   └── endpoints/    # auth, products, users
│   │   └── v2/
│   │       ├── api.py        # v2 router
│   │       └── endpoints/    # products
│   ├── core/
│   │   ├── config.py         # Pydantic Settings
│   │   ├── security.py       # JWT + password hashing
│   │   ├── logging.py        # Logging setup
│   │   └── exceptions.py     # Global exception handlers
│   ├── db/
│   │   ├── base.py           # SQLAlchemy DeclarativeBase
│   │   └── session.py        # Engine and session factory
│   ├── models/               # SQLAlchemy models
│   ├── schemas/              # Pydantic schemas
│   └── services/             # Business logic (CRUDBase)
├── tests/                    # Pytest test suite
├── alembic/                  # Database migrations
├── .env.example              # Environment variable template
├── Dockerfile                # Multi-stage Docker build
├── docker-compose.yml        # Container orchestration
├── pyproject.toml            # Project metadata and tool config
└── requirements.txt          # Pinned dependencies
```

## Quick Start

### 1. Clone & Setup

```bash
git clone <repo-url> && cd FastAPI-Boilerplate
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # Linux/Mac
```

### 2. Configure Environment

```bash
cp .env.example .env
# Edit .env with your settings (especially SECRET_KEY)
```

### 3. Install & Run

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### 4. Open Docs

- Swagger UI: [http://localhost:8000/api/docs](http://localhost:8000/api/docs)
- ReDoc: [http://localhost:8000/api/redoc](http://localhost:8000/api/redoc)

## Docker

```bash
docker compose up --build
```

## Testing

```bash
pytest
```

## Database Migrations

```bash
# Generate a new migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head
```

## API Endpoints

| Method | Endpoint                  | Auth | Description          |
|--------|---------------------------|------|----------------------|
| POST   | `/api/v1/auth/register`   | No   | Register new user    |
| POST   | `/api/v1/auth/login`      | No   | Login (get JWT)      |
| GET    | `/api/v1/users/me`        | Yes  | Current user profile |
| GET    | `/api/v1/products/`       | No   | List all products    |
| GET    | `/api/v1/products/{id}`   | No   | Get product by ID    |
| POST   | `/api/v1/products/`       | Yes  | Create product       |
| PUT    | `/api/v1/products/{id}`   | Yes  | Update product       |
| DELETE | `/api/v1/products/{id}`   | Yes  | Delete product       |
| GET    | `/health`                 | No   | Health check         |
