from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.db.session import get_db
from app.models.permission import Permission
from app.schemas.role import PermissionRead

router = APIRouter(prefix="/permissions", tags=["permissions"])

# Получить все права
@router.get("/", response_model=List[PermissionRead])
def get_permissions(db: Session = Depends(get_db)):
    return db.query(Permission).all()

# Создать право
@router.post("/", response_model=PermissionRead)
def create_permission(name: str, db: Session = Depends(get_db)):
    db_perm = Permission(name=name)
    db.add(db_perm)
    db.commit()
    db.refresh(db_perm)
    return db_perm
