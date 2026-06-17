from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from tjg_api.db.models import Base
from tjg_api.main import create_app


def test_register_login_and_get_me():
    client = _auth_client()

    register_response = client.post(
        "/api/auth/register",
        json={
            "email": "Member@Example.com",
            "password": "correct-horse-battery",
            "displayName": "TJ 情報員",
            "ageConfirmed": True,
            "termsAccepted": True,
        },
    )

    assert register_response.status_code == 201
    registered = register_response.json()
    assert registered["user"]["email"] == "member@example.com"
    assert registered["user"]["role"] == "member"
    assert registered["user"]["displayName"] == "TJ 情報員"
    assert registered["user"]["isEmailVerified"] is False
    assert registered["tokenType"] == "bearer"
    assert registered["accessToken"]
    assert "password" not in registered["user"]

    login_response = client.post(
        "/api/auth/login",
        json={"email": "member@example.com", "password": "correct-horse-battery"},
    )

    assert login_response.status_code == 200
    token = login_response.json()["accessToken"]

    me_response = client.get("/api/me", headers=_auth_header(token))

    assert me_response.status_code == 200
    assert me_response.json()["email"] == "member@example.com"


def test_register_rejects_missing_age_or_terms_consent():
    client = _auth_client()

    response = client.post(
        "/api/auth/register",
        json={
            "email": "member@example.com",
            "password": "correct-horse-battery",
            "ageConfirmed": False,
            "termsAccepted": True,
        },
    )

    assert response.status_code == 422
    assert "ageConfirmed" in response.json()["detail"]


def test_register_rejects_duplicate_email():
    client = _auth_client()
    payload = {
        "email": "member@example.com",
        "password": "correct-horse-battery",
        "ageConfirmed": True,
        "termsAccepted": True,
    }

    first = client.post("/api/auth/register", json=payload)
    second = client.post("/api/auth/register", json=payload)

    assert first.status_code == 201
    assert second.status_code == 409
    assert "already exists" in second.json()["detail"]


def test_login_rejects_invalid_password():
    client = _auth_client()
    _register_member(client)

    response = client.post(
        "/api/auth/login",
        json={"email": "member@example.com", "password": "wrong-password"},
    )

    assert response.status_code == 401
    assert "Invalid email or password" in response.json()["detail"]


def test_guest_recommendation_is_not_saved_and_me_requires_auth():
    client = _auth_client()

    recommendation_response = client.post(
        "/api/recommendations",
        json={
            "gameCode": "lotto649",
            "strategy": "balanced",
            "count": 1,
            "targetDrawNo": "113000003",
            "disclaimerAccepted": True,
        },
    )
    records_response = client.get("/api/recommendations/me")

    assert recommendation_response.status_code == 200
    assert records_response.status_code == 401
    assert "Authorization bearer token is required" in records_response.json()["detail"]


def test_authenticated_recommendation_is_saved_for_current_member():
    client = _auth_client()
    token = _register_member(client)

    recommendation_response = client.post(
        "/api/recommendations",
        headers=_auth_header(token),
        json={
            "gameCode": "lotto649",
            "strategy": "balanced",
            "count": 2,
            "targetDrawNo": "113000003",
            "disclaimerAccepted": True,
        },
    )
    records_response = client.get("/api/recommendations/me", headers=_auth_header(token))

    assert recommendation_response.status_code == 200
    assert records_response.status_code == 200
    records = records_response.json()
    assert len(records) == 2
    assert records[0]["gameCode"] == "lotto649"
    assert records[0]["strategy"] == "balanced"
    assert records[0]["modelVersion"] == "rules-v0.1.0"
    assert records[0]["targetDrawNo"] == "113000003"
    assert records[0]["disclaimerAccepted"] is True
    assert [1, 2, 4, 5, 6, 18] in [record["mainNumbers"] for record in records]
    assert [2, 4, 5, 6, 18, 29] in [record["mainNumbers"] for record in records]
    assert records[0]["specialNumbers"] is None
    assert records[0]["score"] == 0.25
    assert "不保證中獎" in records[0]["disclaimer"]
    assert "createdAt" in records[0]


def test_invalid_bearer_token_is_rejected_for_optional_save():
    client = _auth_client()

    response = client.post(
        "/api/recommendations",
        headers=_auth_header("invalid-token"),
        json={
            "gameCode": "lotto649",
            "strategy": "balanced",
            "count": 1,
            "disclaimerAccepted": True,
        },
    )

    assert response.status_code == 401
    assert "Invalid or expired bearer token" in response.json()["detail"]


def _auth_client() -> TestClient:
    engine = create_engine(
        "sqlite+pysqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    session_factory = sessionmaker(bind=engine)
    return TestClient(
        create_app(
            session_factory=session_factory,
            auth_token_secret="test-auth-secret",
        )
    )


def _register_member(client: TestClient) -> str:
    response = client.post(
        "/api/auth/register",
        json={
            "email": "member@example.com",
            "password": "correct-horse-battery",
            "ageConfirmed": True,
            "termsAccepted": True,
        },
    )
    assert response.status_code == 201
    return str(response.json()["accessToken"])


def _auth_header(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}
