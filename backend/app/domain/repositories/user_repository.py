from abc import ABC, abstractmethod
from typing import Optional
from app.domain.models.user import User

class UserRepository(ABC):
    """Abstract repository for user operations"""
    
    @abstractmethod
    async def get_by_username(self, username: str) -> Optional[User]:
        """Get user by username"""
        pass
    
    @abstractmethod
    async def get_by_id(self, user_id: str) -> Optional[User]:
        """Get user by ID"""
        pass
    
    @abstractmethod
    async def get_by_email(self, email: str) -> Optional[User]:
        """Get user by email"""
        pass
    
    @abstractmethod
    async def create(self, user: User) -> User:
        """Create a new user"""
        pass
