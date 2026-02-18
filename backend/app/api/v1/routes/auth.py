from datetime import timedelta
from fastapi import APIRouter, status, HTTPException, Depends
from app.domain.schemas.auth_schema import LoginSchema, TokenSchema
from app.core.security import verify_password, create_access_token
from app.core.config import settings
from app.infrastructure.repositories.user_repository_impl import UserRepositoryImpl
from app.infrastructure.database.mongodb import db

router = APIRouter()

async def get_user_repository():
    """Dependency to get user repository"""
    database = await db.get_database()
    return UserRepositoryImpl(database)

@router.post("/login", response_model=TokenSchema, status_code=status.HTTP_200_OK)
async def login(credentials: LoginSchema, user_repo: UserRepositoryImpl = Depends(get_user_repository)):
    """Login and get access token"""
    # Get user by username
    user = await user_repo.get_by_username(credentials.username)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Verify password
    if not verify_password(credentials.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Check if user is active
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User account is inactive",
        )
    
    # Create access token
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username},
        expires_delta=access_token_expires
    )
    
    return TokenSchema(access_token=access_token, token_type="bearer")

@router.post("/logout", status_code=status.HTTP_200_OK)
async def logout():
    """Logout"""
    # In a real application, you would invalidate the token here
    # For now, just return a success response
    return {"message": "Logged out successfully"}
