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
