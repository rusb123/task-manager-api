# Task Manager API

A RESTful API for managing personal tasks, built with **FastAPI**, **PostgreSQL**, and **JWT authentication**.

## Features

- User registration and login with JWT tokens
- Full CRUD for tasks (create, read, update, delete)
- Filter tasks by status and priority
- Dockerized — runs with a single command
- 100% test coverage for all endpoints

## Tech Stack

| Layer | Technology |
|---|---|
| Framework | FastAPI |
| Database | PostgreSQL + SQLAlchemy ORM |
| Auth | JWT (python-jose + passlib/bcrypt) |
| Testing | pytest + httpx |
| Deploy | Docker + Docker Compose |

## Getting Started

### With Docker (recommended)

```bash
docker-compose up --build
```

API will be available at `http://localhost:8000`  
Interactive docs: `http://localhost:8000/docs`

### Local development

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env
# Edit .env with your database credentials

uvicorn app.main:app --reload
```

### Run tests

```bash
pytest tests/ -v
```

## API Endpoints

### Auth

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/register` | Register a new user |
| POST | `/auth/login` | Login and get JWT token |

### Tasks (require Bearer token)

| Method | Endpoint | Description |
|---|---|---|
| GET | `/tasks/` | List all tasks (filterable) |
| POST | `/tasks/` | Create a new task |
| GET | `/tasks/{id}` | Get a single task |
| PATCH | `/tasks/{id}` | Update a task |
| DELETE | `/tasks/{id}` | Delete a task |

### Query parameters for `GET /tasks/`

- `completed=true/false` — filter by completion status
- `priority=low/medium/high` — filter by priority

## Project Structure

```
task-manager-api/
├── app/
│   ├── main.py          # FastAPI app entry point
│   ├── config.py        # Settings from environment
│   ├── database.py      # SQLAlchemy setup
│   ├── schemas.py       # Pydantic request/response models
│   ├── security.py      # JWT and password hashing
│   ├── models/
│   │   ├── user.py
│   │   └── task.py
│   └── routers/
│       ├── auth.py
│       └── tasks.py
├── tests/
│   ├── conftest.py
│   ├── test_auth.py
│   └── test_tasks.py
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```
