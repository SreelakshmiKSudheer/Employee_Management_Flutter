from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class DepartmentSchema(BaseModel):
    """Department schema for API responses"""
    id: Optional[str] = None
    name: str
    description: Optional[str] = None
    manager_id: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

class CreateDepartmentSchema(BaseModel):
    """Department schema for creating new departments"""
    name: str
    description: Optional[str] = None
    manager_id: Optional[str] = None
