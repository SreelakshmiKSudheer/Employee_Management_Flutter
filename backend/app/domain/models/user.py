from typing import Optional
from datetime import datetime
from pydantic import BaseModel

class User(BaseModel):
    """User domain model"""
    id: Optional[str] = None
    username: str
    email: str
    hashed_password: str
    is_active: bool = True
    is_admin: bool = False
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True
