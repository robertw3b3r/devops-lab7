def test_get_existing_user(client):
    response = client.get("/api/v1/users/1")

    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "name": "Ivan Ivanov",
        "age": 30,
        "male": True,
    }


def test_get_missing_user(client):
    response = client.get("/api/v1/users/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}


def test_get_users(client):
    response = client.get("/api/v1/users/")

    assert response.status_code == 200
    assert [user["name"] for user in response.json()] == [
        "Ivan Ivanov",
        "Petr Petrov",
    ]


def test_create_user(client):
    response = client.post(
        "/api/v1/users/",
        json={"name": "Test User", "age": 20, "male": False},
    )

    assert response.status_code == 201
    user_id = response.json()
    assert isinstance(user_id, int)
    assert client.get(f"/api/v1/users/{user_id}").json() == {
        "id": user_id,
        "name": "Test User",
        "age": 20,
        "male": False,
    }


def test_update_user(client):
    response = client.put("/api/v1/users/1", json={"name": "New Ivan"})

    assert response.status_code == 204
    assert client.get("/api/v1/users/1").json()["name"] == "New Ivan"


def test_delete_user(client):
    response = client.delete("/api/v1/users", params={"user_id": 2})

    assert response.status_code == 204
    assert client.get("/api/v1/users/2").status_code == 404
