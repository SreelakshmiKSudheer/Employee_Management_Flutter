from typing import Optional
from datetime import datetime
from pydantic import BaseModel

class Employee(BaseModel):
    """Employee domain model"""
    id: Optional[str] = None
    first_name: str
    last_name: str
    email: str
    phone: Optional[str] = None
    department_id: str
    position: str
    hire_date: datetime
    salary: float
    status: str = "active"
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True
