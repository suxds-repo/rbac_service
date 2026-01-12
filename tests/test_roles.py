import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app

transport = ASGITransport(app=app)
base_url = "http://test"

@pytest.mark.asyncio
async def test_create_role_and_assign():
    async with AsyncClient(transport=transport, base_url=base_url) as client:
        # Вход админа
        login = await client.post("/auth/login", json={
            "email": "admin@example.com",
            "password": "adminpass"
        })
        token = login.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}

        # Создаём роль с permission
        response = await client.post("/roles/", json={"name": "admin4", "permission_ids": [1]}, headers=headers)
        assert response.status_code == 200
        role_id = response.json()["id"]

        # Назначаем роль пользователю
        response = await client.post("/roles/assign", params={"user_id": 1, "role_id": role_id}, headers=headers)
        assert response.status_code == 200
