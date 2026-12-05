
# Student API

![CI](https://github.com/alvanoghlu/student-api/actions/workflows/ci.yml/badge.svg)

A RESTful API for managing students, built with FastAPI, SQLAlchemy, and PostgreSQL.

## Features

- Student CRUD operations
- User registration and authentication
- Password hashing with Argon2
- JWT-based authentication
- Protected API endpoints
- Environment-based configuration using Pydantic Settings
- CORS middleware
- Automated tests with Pytest
- Code quality checks with Ruff
- Docker containerization
- Multi-container setup with Docker Compose
- PostgreSQL data persistence using Docker volumes
- Automated CI pipeline with GitHub Actions

## Tech Stack

- Python 3.13
- FastAPI
- SQLAlchemy
- PostgreSQL
- Pydantic
- Pydantic Settings
- PyJWT
- pwdlib
- Pytest
- Ruff
- Docker
- Docker Compose
- GitHub Actions

## API Documentation

Interactive API documentation is available through Swagger UI.

![API docs](docs/swagger.png)

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/alvanoghlu/student-api.git
cd student-api
```

### 2. Create and activate a virtual environment

```powershell
py -3.13 -m venv .venv
```

Activate the environment:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create your local `.env` file from the example:

```powershell
copy .env.example .env
```

Open `.env` and configure the following variables:

| Variable | Description |
|---|---|
| `DATABASE_URL` | PostgreSQL database connection URL |
| `TEST_DATABASE_URL` | PostgreSQL test database connection URL |
| `SECRET_KEY` | Secret key used to sign JWT access tokens |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | JWT access token expiration time in minutes |
| `ALLOWED_ORIGINS` | Frontend origins allowed by CORS |

Replace all placeholder values with your own configuration.

Make sure both PostgreSQL databases exist before running the application and tests.

**Security:** Never commit your `.env` file or expose your secret key. The `.env.example` file contains placeholders only.

## Run the Application

```powershell
python -m uvicorn main:app --reload
```

API base URL:

`http://127.0.0.1:8000`

Swagger UI:

`http://127.0.0.1:8000/docs`

## Run with Docker Compose

Make sure Docker Desktop is running and `.env.docker` is configured with the required environment variables.

Start the API and PostgreSQL containers:

```powershell
docker compose --env-file .env.docker up --build
```

API base URL:

`http://localhost:8000`

Swagger UI:

`http://localhost:8000/docs`

Stop the containers:

```powershell
docker compose --env-file .env.docker down
```

The PostgreSQL database uses a named Docker volume to persist data between container restarts.

To remove containers and the database volume:

```powershell
docker compose --env-file .env.docker down -v
```

**Warning:** The `-v` option deletes the persisted database volume and its data.

## Authentication

The API uses JWT Bearer authentication.

Authentication endpoints:

| Method | Path | Auth | Description |
|---|---|---|---|
| POST | `/register` | No | Register a new user |
| POST | `/login` | No | Authenticate and obtain a JWT access token |

Protected endpoints require a valid JWT access token in the Authorization header.

```http
Authorization: Bearer <access_token>
```

## API Endpoints

| Method | Path | Auth | Description |
|---|---|---|---|
| GET | `/health` | No | Check API health |
| POST | `/register` | No | Register a new user |
| POST | `/login` | No | Authenticate and obtain a JWT token |
| GET | `/students` | Yes | Retrieve all students |
| GET | `/students/{student_id}` | Yes | Retrieve a student by ID |
| POST | `/students` | Yes | Create a new student |
| PUT | `/students/{student_id}` | Yes | Update a student |
| DELETE | `/students/{student_id}` | Yes | Delete a student |

## Architecture

### System Architecture

```mermaid
flowchart TD
    A[Client] --> B[FastAPI Application]
    B --> C[Authentication Dependency]
    C --> D[JWT Token Validation]
    B --> E[SQLAlchemy ORM]
    E --> F[(PostgreSQL Database)]
```

### Authentication Flow

```mermaid
sequenceDiagram
    participant C as Client
    participant API as FastAPI
    participant Auth as Auth Dependency
    participant DB as PostgreSQL

    C->>API: POST /login
    API->>DB: Find user
    DB-->>API: User data
    API-->>C: JWT Access Token

    C->>API: GET /students + Bearer Token
    API->>Auth: Validate JWT
    Auth-->>API: Authenticated user
    API->>DB: Query students
    DB-->>API: Student records
    API-->>C: 200 OK + JSON
```

## Tests

The project uses Pytest and FastAPI TestClient.

Tests run against a separate PostgreSQL test database to protect the main database.

Run all tests:

```powershell
python -m pytest -v
```

Check code quality:

```powershell
python -m ruff check .
```

Check code formatting:

```powershell
python -m ruff format --check .
```

Format code:

```powershell
python -m ruff format .
```

## Continuous Integration (CI)

GitHub Actions automatically runs the CI workflow on every push and pull request.

The workflow:

- Sets up a Python environment
- Starts a PostgreSQL service container
- Installs project dependencies
- Runs automated tests with Pytest
- Checks code quality with Ruff

The CI status badge at the top of this README displays the latest workflow status.