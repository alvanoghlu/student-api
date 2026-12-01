# Student API

A RESTful API for managing students, built with FastAPI, SQLAlchemy, and PostgreSQL.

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

```bash
py -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
py -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/school
TEST_DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/school_test
```

Replace `YOUR_PASSWORD` with your PostgreSQL password.

Make sure both PostgreSQL databases exist before running the application and tests.

## Run the Application

```bash
py -m uvicorn main:app --reload
```

API base URL:

`http://127.0.0.1:8000`

Swagger UI:

`http://127.0.0.1:8000/docs`

## Endpoints

| Method | Path | Description | Status Codes |
|---|---|---|---|
| GET | `/health` | Check API health | 200 |
| GET | `/students` | Retrieve all students | 200 |
| GET | `/students/{student_id}` | Retrieve a student by ID | 200, 404 |
| POST | `/students` | Create a new student | 201, 422 |
| PUT | `/students/{student_id}` | Update a student | 200, 404, 422 |
| DELETE | `/students/{student_id}` | Delete a student | 204, 404 |

## Tests

The project uses Pytest and FastAPI TestClient.

Tests run against a separate PostgreSQL test database to protect production data.

Run all tests:

```bash
py -m pytest -v
```

Check code quality:

```bash
py -m ruff check .
```

Format code:

```bash
py -m ruff format .
```