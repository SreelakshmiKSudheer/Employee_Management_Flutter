from pydantic import BaseModel, EmailStr

class LoginSchema(BaseModel):
    """Login schema"""
    username: str
    password: str

class TokenSchema(BaseModel):
    """Token schema"""
    access_token: str
    token_type: str = "bearer"
