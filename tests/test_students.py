def test_create_student(auth_client):
    response = auth_client.post("/students", json={"name": "Nigar"})

    assert response.status_code == 201
    assert "id" in response.json()


def test_get_student(auth_client):
    create_response = auth_client.post("/students", json={"name": "Nigar"})

    student_id = create_response.json()["id"]

    response = auth_client.get(f"/students/{student_id}")

    assert response.status_code == 200
    assert response.json()["name"] == "Nigar"


def test_student_not_found(auth_client):
    response = auth_client.get("/students/999")

    assert response.status_code == 404


def test_create_student_invalid_name(auth_client):
    response = auth_client.post("/students", json={"name": "A"})

    assert response.status_code == 422


def test_delete_student(auth_client):
    create_response = auth_client.post("/students", json={"name": "Nigar"})

    student_id = create_response.json()["id"]

    delete_response = auth_client.delete(f"/students/{student_id}")

    assert delete_response.status_code == 204

    get_response = auth_client.get(f"/students/{student_id}")

    assert get_response.status_code == 404
