from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi
from app.routers import auth, roles, permissions, users
from app.db.session import Base, engine

app = FastAPI(title="RBAC Service")

Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(roles.router)
app.include_router(permissions.router)
app.include_router(users.router)

# Swagger с Bearer JWT
def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    openapi_schema = get_openapi(
        title="RBAC Service",
        version="1.0",
        description="RBAC FastAPI Service",
        routes=app.routes,
    )
    openapi_schema["components"]["securitySchemes"] = {
        "BearerAuth": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT",
        }
    }
    # Применяем ко всем эндпоинтам
    for path in openapi_schema["paths"].values():
        for operation in path.values():
            operation["security"] = [{"BearerAuth": []}]
    app.openapi_schema = openapi_schema
    return app.openapi_schema

app.openapi = custom_openapi


@app.get("/")
def root():
    return {"message": "RBAC Service is running"}

