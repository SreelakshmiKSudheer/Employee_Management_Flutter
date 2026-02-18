from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class EmployeeSchema(BaseModel):
    """Employee schema for API responses"""
    id: Optional[str] = None
    first_name: str
    last_name: str
    email: EmailStr
    phone: Optional[str] = None
    department_id: str
    position: str
    hire_date: datetime
    salary: float
    status: str
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

class CreateEmployeeSchema(BaseModel):
    """Employee schema for creating new employees"""
    first_name: str
    last_name: str
    email: EmailStr
    phone: Optional[str] = None
    department_id: str
    position: str
    hire_date: datetime
    salary: float
    status: str = "active"
