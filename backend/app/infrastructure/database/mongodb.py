from motor.motor_asyncio import AsyncClient, AsyncDatabase
from app.infrastructure.database.base import Database
from app.core.config import settings

class MongoDB(Database):
    """MongoDB database implementation"""
    
    def __init__(self):
        self.client: AsyncClient = None
        self.database: AsyncDatabase = None
    
    async def connect(self):
        """Connect to MongoDB"""
        self.client = AsyncClient(settings.MONGODB_URI)
        self.database = self.client[settings.MONGODB_DATABASE]
    
    async def disconnect(self):
        """Disconnect from MongoDB"""
        if self.client:
            self.client.close()
    
    async def get_database(self) -> AsyncDatabase:
        """Get MongoDB database instance"""
        return self.database

# Global database instance
db = MongoDB()
