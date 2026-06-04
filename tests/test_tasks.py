import pytest


@pytest.fixture
def auth_client(client):
    client.post("/auth/register", json={
        "email": "tasks@example.com",
        "username": "taskuser",
        "password": "password123",
    })
    resp = client.post("/auth/login", data={"username": "taskuser", "password": "password123"})
    token = resp.json()["access_token"]
    client.headers.update({"Authorization": f"Bearer {token}"})
    return client


def test_create_task(auth_client):
    response = auth_client.post("/tasks/", json={"title": "Buy groceries", "priority": "high"})
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Buy groceries"
    assert data["priority"] == "high"
    assert data["completed"] is False


def test_get_tasks(auth_client):
    auth_client.post("/tasks/", json={"title": "Task 1"})
    auth_client.post("/tasks/", json={"title": "Task 2"})
    response = auth_client.get("/tasks/")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_update_task(auth_client):
    task_id = auth_client.post("/tasks/", json={"title": "Old title"}).json()["id"]
    response = auth_client.patch(f"/tasks/{task_id}", json={"title": "New title", "completed": True})
    assert response.status_code == 200
    assert response.json()["title"] == "New title"
    assert response.json()["completed"] is True


def test_delete_task(auth_client):
    task_id = auth_client.post("/tasks/", json={"title": "To delete"}).json()["id"]
    assert auth_client.delete(f"/tasks/{task_id}").status_code == 204
    assert auth_client.get(f"/tasks/{task_id}").status_code == 404


def test_filter_by_completed(auth_client):
    auth_client.post("/tasks/", json={"title": "Done"})
    task_id = auth_client.post("/tasks/", json={"title": "Todo"}).json()["id"]
    auth_client.patch(f"/tasks/{task_id}", json={"completed": True})

    done = auth_client.get("/tasks/?completed=true").json()
    assert all(t["completed"] for t in done)
