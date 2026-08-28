def test_register_user(client):
    response = client.post(
        "/auth/register",
        json={
            "full_name": "Test Tenant",
            "email": "pytest_tenant@example.com",
            "phone": "9876543210",
            "password": "Test@12345",
            "role": "Tenant",
        },
    )

    assert response.status_code == 201


def test_login_user(client):
    client.post(
        "/auth/register",
        json={
            "full_name": "Login Tenant",
            "email": "login@example.com",
            "phone": "9876543210",
            "password": "Test@12345",
            "role": "Tenant",
        },
    )

    response = client.post(
        "/auth/login",
        json={
            "email": "login@example.com",
            "password": "Test@12345",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert "access_token" in data
    assert "refresh_token" in data
    assert data["token_type"] == "bearer"


def test_invalid_login(client):
    response = client.post(
        "/auth/login",
        json={
            "email": "doesnotexist@example.com",
            "password": "WrongPassword@123",
        },
    )

    assert response.status_code == 401


def test_me_without_token(client):
    response = client.get("/auth/me")

    assert response.status_code in [401, 403]


def test_refresh_invalid_token(client):
    response = client.post(
        "/auth/refresh",
        json={
            "refresh_token": "invalid-token",
        },
    )

    assert response.status_code == 401