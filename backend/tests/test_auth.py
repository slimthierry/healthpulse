import pytest
from httpx import AsyncClient


class TestRegister:
    async def test_register_success(self, client: AsyncClient):
        payload = {
            "email": "newuser@example.com",
            "username": "newuser",
            "password": "StrongPass1!",
            "full_name": "New User",
        }
        response = await client.post("/api/v1/auth/register", json=payload)
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["data"]["email"] == payload["email"]
        assert data["data"]["username"] == payload["username"]
        assert data["data"]["full_name"] == payload["full_name"]

    async def test_register_without_full_name(self, client: AsyncClient):
        payload = {
            "email": "nofullname@example.com",
            "username": "nofullname",
            "password": "StrongPass1!",
        }
        response = await client.post("/api/v1/auth/register", json=payload)
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["data"]["full_name"] is None

    async def test_register_duplicate_email(self, client: AsyncClient, registered_user: dict):
        payload = {
            "email": registered_user["email"],
            "username": "differentuser",
            "password": "AnotherPass1!",
        }
        response = await client.post("/api/v1/auth/register", json=payload)
        assert response.status_code == 409
        data = response.json()
        assert data["success"] is False

    async def test_register_duplicate_username(self, client: AsyncClient, registered_user: dict):
        payload = {
            "email": "different@example.com",
            "username": registered_user["username"],
            "password": "AnotherPass1!",
        }
        response = await client.post("/api/v1/auth/register", json=payload)
        assert response.status_code == 409
        data = response.json()
        assert data["success"] is False

    async def test_register_invalid_email(self, client: AsyncClient):
        payload = {
            "email": "not-an-email",
            "username": "badmail",
            "password": "StrongPass1!",
        }
        response = await client.post("/api/v1/auth/register", json=payload)
        assert response.status_code == 422


class TestLogin:
    async def test_login_success(self, client: AsyncClient, registered_user: dict):
        response = await client.post(
            "/api/v1/auth/login",
            json={
                "email": registered_user["email"],
                "password": registered_user["password"],
            },
        )
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "access_token" in data["data"]
        assert "refresh_token" in data["data"]
        assert data["data"]["token_type"] == "bearer"

    async def test_login_wrong_password(self, client: AsyncClient, registered_user: dict):
        response = await client.post(
            "/api/v1/auth/login",
            json={
                "email": registered_user["email"],
                "password": "WrongPassword!",
            },
        )
        assert response.status_code == 401
        data = response.json()
        assert data["success"] is False

    async def test_login_nonexistent_user(self, client: AsyncClient):
        response = await client.post(
            "/api/v1/auth/login",
            json={
                "email": "nobody@example.com",
                "password": "Whatever1!",
            },
        )
        assert response.status_code == 401


class TestMe:
    async def test_me_authenticated(self, client: AsyncClient, auth_headers: dict):
        response = await client.get("/api/v1/auth/me", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["data"]["email"] == "test@example.com"
        assert data["data"]["username"] == "testuser"

    async def test_me_unauthorized(self, client: AsyncClient):
        response = await client.get("/api/v1/auth/me")
        assert response.status_code in (401, 403)

    async def test_me_invalid_token(self, client: AsyncClient):
        response = await client.get(
            "/api/v1/auth/me",
            headers={"Authorization": "Bearer invalid-token"},
        )
        assert response.status_code == 401
