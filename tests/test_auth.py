def test_register(client):
    response = client.post("/auth/register", json={
        "email": "test@example.com",
        "username": "testuser",
        "password": "secret123",
    })
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "test@example.com"
    assert data["username"] == "testuser"


def test_register_duplicate_email(client):
    payload = {"email": "dup@example.com", "username": "user1", "password": "pass"}
    client.post("/auth/register", json=payload)
    payload["username"] = "user2"
    response = client.post("/auth/register", json=payload)
    assert response.status_code == 400


def test_login(client):
    client.post("/auth/register", json={
        "email": "login@example.com",
        "username": "loginuser",
        "password": "mypassword",
    })
    response = client.post("/auth/login", data={
        "username": "loginuser",
        "password": "mypassword",
    })
    assert response.status_code == 200
    assert "access_token" in response.json()


def test_login_wrong_password(client):
    client.post("/auth/register", json={
        "email": "x@example.com",
        "username": "xuser",
        "password": "correct",
    })
    response = client.post("/auth/login", data={"username": "xuser", "password": "wrong"})
    assert response.status_code == 401
