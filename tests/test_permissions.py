import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app

transport = ASGITransport(app=app)
base_url = "http://test"

@pytest.mark.asyncio
async def test_create_permission():
    async with AsyncClient(transport=transport, base_url=base_url) as client:
        # Вход админа (предварительно зарегистрировать admin)
        login = await client.post("/auth/login", json={
            "email": "admin@example.com",
            "password": "adminpass"
        })
        token = login.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}

        response = await client.post("/permissions/", json={
            "name": "view_user2s",
            "description": "Allows viewing users"
        }, headers=headers)

        assert response.status_code == 200
        assert "id" in response.json()
