def test_create_student(client):
    response = client.post(
        "/students",
        json={"name": "Nigar"}
    )

    assert response.status_code == 201
    assert "id" in response.json()


def test_get_student(client):
    create_response = client.post(
        "/students",
        json={"name": "Nigar"}
    )

    student_id = create_response.json()["id"]

    response = client.get(f"/students/{student_id}")

    assert response.status_code == 200
    assert response.json()["name"] == "Nigar"


def test_student_not_found(client):
    response = client.get("/students/999")

    assert response.status_code == 404


def test_create_student_invalid_name(client):
    response = client.post(
        "/students",
        json={"name": "A"}
    )

    assert response.status_code == 422


def test_delete_student(client):
    create_response = client.post(
        "/students",
        json={"name": "Nigar"}
    )

    student_id = create_response.json()["id"]

    delete_response = client.delete(f"/students/{student_id}")

    assert delete_response.status_code == 204

    get_response = client.get(f"/students/{student_id}")

    assert get_response.status_code == 404