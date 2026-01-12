from pydantic import BaseModel
from typing import List

class PermissionRead(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True

class RoleRead(BaseModel):
    id: int
    name: str
    permissions: List[PermissionRead] = []

    class Config:
        from_attributes = True

class RoleCreate(BaseModel):
    name: str
    permission_ids: List[int] = []
