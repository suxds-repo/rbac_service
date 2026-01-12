from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.user import User
from app.dependencies.permissions import require_permission

router = APIRouter(prefix="/users", tags=["users"])


# Получить список всех пользователей — только с permission "view_users"
@router.get("/", response_model=list[dict])
def list_users(db: Session = Depends(get_db), user: User = Depends(require_permission("view_users"))):
    users = db.query(User).all()
    return [{"id": u.id, "email": u.email, "is_active": u.is_active} for u in users]
