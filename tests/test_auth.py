import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app

transport = ASGITransport(app=app)
base_url = "http://test"

@pytest.mark.asyncio
async def test_register_and_login():
    async with AsyncClient(transport=transport, base_url=base_url) as client:
        # Регистрация
        response = await client.post("/auth/register", json={
            "email": "user@example.com",
            "password": "123456"
        })
        assert response.status_code == 200

        # Логин
        response = await client.post("/auth/login", json={
            "email": "user@example.com",
            "password": "123456"
        })
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
