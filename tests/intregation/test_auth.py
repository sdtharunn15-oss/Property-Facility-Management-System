from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_register_user():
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

    assert response.status_code in [201, 400]


def test_login_user():
    response = client.post(
        "/auth/login",
        json={
            "email": "pytest_tenant@example.com",
            "password": "Test@12345",
        },
    )

    assert response.status_code in [200, 401]


def test_invalid_login():
    response = client.post(
        "/auth/login",
        json={
            "email": "doesnotexist@example.com",
            "password": "WrongPassword@123",
        },
    )

    assert response.status_code == 401


def test_me_without_token():
    response = client.get("/auth/me")

    assert response.status_code in [401, 403]


def test_refresh_invalid_token():
    response = client.post(
        "/auth/refresh",
        json={
            "refresh_token": "invalid-token",
        },
    )

    assert response.status_code == 401