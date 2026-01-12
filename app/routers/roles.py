from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.db.session import get_db
from app.models.role import Role
from app.models.permission import Permission
from app.models.user import User
from app.schemas.role import RoleCreate, RoleRead

router = APIRouter(prefix="/roles", tags=["roles"])

# Получить все роли
@router.get("/", response_model=List[RoleRead])
def get_roles(db: Session = Depends(get_db)):
    return db.query(Role).all()


@router.post("/", response_model=RoleRead)
def create_role(role: RoleCreate, db: Session = Depends(get_db)):
    existing_role = db.query(Role).filter(Role.name == role.name).first()
    if existing_role:
        raise HTTPException(status_code=400, detail="Role already exists")

    db_role = Role(name=role.name)
    if role.permission_ids:
        permissions = db.query(Permission).filter(Permission.id.in_(role.permission_ids)).all()
        db_role.permissions = permissions
    db.add(db_role)
    db.commit()
    db.refresh(db_role)
    return db_role


# Назначить роль пользователю
@router.post("/assign")
def assign_role(user_id: int, role_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    role = db.query(Role).filter(Role.id == role_id).first()
    if not user or not role:
        raise HTTPException(404, "User or Role not found")
    if role not in user.roles:
        user.roles.append(role)
        db.commit()
    return {"msg": f"Role '{role.name}' assigned to user '{user.email}'"}
