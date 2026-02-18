from abc import ABC, abstractmethod

class Database(ABC):
    """Base class for database connections"""
    
    @abstractmethod
    async def connect(self):
        """Connect to database"""
        pass
    
    @abstractmethod
    async def disconnect(self):
        """Disconnect from database"""
        pass
    
    @abstractmethod
    async def get_database(self):
        """Get database instance"""
        pass
