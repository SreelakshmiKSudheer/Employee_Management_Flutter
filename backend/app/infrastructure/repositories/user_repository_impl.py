from typing import Optional
from motor.motor_asyncio import AsyncDatabase
from app.domain.models.user import User
from app.domain.repositories.user_repository import UserRepository

class UserRepositoryImpl(UserRepository):
    """User repository implementation using MongoDB"""
    
    def __init__(self, database: AsyncDatabase):
        self.db = database
        self.collection = database["users"]
    
    async def get_by_username(self, username: str) -> Optional[User]:
        """Get user by username"""
        user_doc = await self.collection.find_one({"username": username})
        if user_doc:
            return User(**user_doc)
        return None
    
    async def get_by_id(self, user_id: str) -> Optional[User]:
        """Get user by ID"""
        user_doc = await self.collection.find_one({"_id": user_id})
        if user_doc:
            return User(**user_doc)
        return None
    
    async def get_by_email(self, email: str) -> Optional[User]:
        """Get user by email"""
        user_doc = await self.collection.find_one({"email": email})
        if user_doc:
            return User(**user_doc)
        return None
    
    async def create(self, user: User) -> User:
        """Create a new user"""
        result = await self.collection.insert_one(user.model_dump(exclude={"id"}))
        user.id = str(result.inserted_id)
        return user
