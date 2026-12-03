from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from config import settings
from database import get_db
from db_models import Base

test_engine = create_engine(settings.test_database_url)

TestingSessionLocal = sessionmaker(bind=test_engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


import pytest
from fastapi.testclient import TestClient

from main import app


@pytest.fixture
def client():
    Base.metadata.create_all(test_engine)

    app.dependency_overrides[get_db] = override_get_db

    yield TestClient(app)

    Base.metadata.drop_all(test_engine)
    app.dependency_overrides.clear()


@pytest.fixture
def auth_client(client):
    register_response = client.post(
        "/register",
        json={
            "email": "student-test@example.com",
            "password": "StrongPass123",
        },
    )

    assert register_response.status_code == 201

    login_response = client.post(
        "/login",
        data={
            "username": "student-test@example.com",
            "password": "StrongPass123",
        },
    )

    token = login_response.json()["access_token"]

    client.headers.update({"Authorization": f"Bearer {token}"})

    return client
