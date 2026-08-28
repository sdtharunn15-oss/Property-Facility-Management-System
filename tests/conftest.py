import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from fastapi.testclient import TestClient

from app.database import Base, get_db
from app.main import app


TEST_DATABASE_URL = "sqlite://"


engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={
        "check_same_thread": False,
    },
    poolclass=StaticPool,
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


@pytest.fixture(scope="session", autouse=True)
def setup_database():
    Base.metadata.create_all(bind=engine)

    yield

    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def db():
    session = TestingSessionLocal()

    try:
        yield session
    finally:
        session.close()


@pytest.fixture
def client(db):
    def override_get_db():
        try:
            yield db
        finally:
            pass

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()


@pytest.fixture
def manager_client(db):
    def override_get_db():
        try:
            yield db
        finally:
            pass

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:

        register_response = test_client.post(
            "/auth/register",
            json={
                "full_name": "Test Property Manager",
                "email": "property_manager@test.com",
                "phone": "9876543210",
                "password": "Test@12345",
                "role": "Property Manager",
            },
        )

        if register_response.status_code not in [200, 201, 400]:
            raise AssertionError(
                f"Manager registration failed: "
                f"{register_response.status_code} "
                f"{register_response.text}"
            )

        login_response = test_client.post(
            "/auth/login",
            json={
                "email": "property_manager@test.com",
                "password": "Test@12345",
            },
        )

        if login_response.status_code != 200:
            raise AssertionError(
                f"Manager login failed: "
                f"{login_response.status_code} "
                f"{login_response.text}"
            )

        token = login_response.json()["access_token"]

        test_client.headers.update(
            {
                "Authorization": f"Bearer {token}"
            }
        )

        yield test_client

    app.dependency_overrides.clear()