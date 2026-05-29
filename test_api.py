import pytest
import app


@pytest.fixture
def client():
    app.app.config["TESTING"] = True
    with app.app.test_client() as client:
        yield client


# -------------------
# GET ALL
# -------------------
def test_get_all_todos(client):
    response = client.get("/api/todos")
    assert response.status_code == 200


# -------------------
# CREATE
# -------------------
def test_create_todo(client):
    response = client.post("/api/todos", json={
        "todo": "pytest test task"
    })
    assert response.status_code == 201


# -------------------
# GET ONE (use ID 1)
# -------------------
def test_get_single(client):
    response = client.get("/api/todos/1")
    assert response.status_code in [200, 404]


# -------------------
# UPDATE
# -------------------
def test_update_todo(client):
    response = client.put("/api/todos/1", json={
        "todo": "updated via test"
    })
    assert response.status_code in [200, 404]


# -------------------
# DELETE
# -------------------
def test_delete_todo(client):
    response = client.delete("/api/todos/1")
    assert response.status_code in [200, 404]