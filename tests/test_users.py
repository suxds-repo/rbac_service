import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app

transport = ASGITransport(app=app)
base_url = "http://test"

@pytest.mark.asyncio
async def test_get_users_rbac():
    async with AsyncClient(transport=transport, base_url=base_url) as client:
        # Логин обычного пользователя
        login = await client.post("/auth/login", json={
            "email": "user@example.com",
            "password": "123456"
        })
        token_user = login.json()["access_token"]
        headers_user = {"Authorization": f"Bearer {token_user}"}

        # GET /users обычным пользователем → 403
        response = await client.get("/users/", headers=headers_user)
        assert response.status_code == 403

        # Логин админа
        login = await client.post("/auth/login", json={
            "email": "admin@example.com",
            "password": "adminpass"
        })
        token_admin = login.json()["access_token"]
        headers_admin = {"Authorization": f"Bearer {token_admin}"}

        # GET /users админом → 200
        response = await client.get("/users/", headers=headers_admin)
        assert response.status_code == 200
