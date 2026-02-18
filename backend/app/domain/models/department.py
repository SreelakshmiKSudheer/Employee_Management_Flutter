from typing import Optional
from datetime import datetime
from pydantic import BaseModel

class Department(BaseModel):
    """Department domain model"""
    id: Optional[str] = None
    name: str
    description: Optional[str] = None
    manager_id: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True
