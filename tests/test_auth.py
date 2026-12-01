import time
from datetime import timedelta

from security import create_access_token


def test_register_user(client):
    response = client.post(
        "/register",
        json={
            "email": "test@example.com",
            "password": "StrongPass123",
        },
    )

    assert response.status_code == 201
    assert "id" in response.json()
    assert response.json()["email"] == "test@example.com"
    assert "password" not in response.json()
    assert "hashed_password" not in response.json()


def test_register_duplicate_email(client):
    payload = {
        "email": "test@example.com",
        "password": "StrongPass123",
    }

    client.post("/register", json=payload)
    response = client.post("/register", json=payload)

    assert response.status_code == 409


def test_register_invalid_email(client):
    response = client.post(
        "/register",
        json={
            "email": "invalid-email",
            "password": "StrongPass123",
        },
    )

    assert response.status_code == 422


def test_register_short_password(client):
    response = client.post(
        "/register",
        json={
            "email": "short@example.com",
            "password": "Abc1234",
        },
    )

    assert response.status_code == 422


def test_students_without_token(client):
    response = client.get("/students")

    assert response.status_code == 401


def test_students_with_valid_token(auth_client):
    response = auth_client.get("/students")

    assert response.status_code == 200


def test_students_with_tampered_token(auth_client):
    token = auth_client.headers["Authorization"].split(" ")[1]

    parts = token.split(".")
    parts[1] = "A" + parts[1][1:]

    tampered_token = ".".join(parts)

    response = auth_client.get(
        "/students",
        headers={"Authorization": f"Bearer {tampered_token}"},
    )

    assert response.status_code == 401


def test_expired_token(auth_client):
    token = create_access_token(
        data={"sub": "student-test@example.com"},
        expires_delta=timedelta(seconds=1),
    )

    time.sleep(2)

    response = auth_client.get(
        "/students",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 401
