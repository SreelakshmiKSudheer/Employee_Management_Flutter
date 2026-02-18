from typing import List, Optional
from bson import ObjectId
from app.domain.models.department import Department
from app.domain.repositories.department_repository import DepartmentRepository
from app.infrastructure.database.mongodb import db

class DepartmentRepositoryImpl(DepartmentRepository):
    """MongoDB implementation of DepartmentRepository"""
    
    COLLECTION_NAME = "departments"
    
    async def get_by_id(self, department_id: str) -> Optional[Department]:
        """Get department by ID"""
        database = await db.get_database()
        collection = database[self.COLLECTION_NAME]
        department_doc = await collection.find_one({"_id": ObjectId(department_id)})
        
        if department_doc:
            department_doc['id'] = str(department_doc['_id'])
            return Department(**department_doc)
        return None
    
    async def get_all(self) -> List[Department]:
        """Get all departments"""
        database = await db.get_database()
        collection = database[self.COLLECTION_NAME]
        departments = []
        
        async for department_doc in collection.find():
            department_doc['id'] = str(department_doc['_id'])
            departments.append(Department(**department_doc))
        
        return departments
    
    async def create(self, department: Department) -> Department:
        """Create a new department"""
        database = await db.get_database()
        collection = database[self.COLLECTION_NAME]
        
        department_dict = department.dict(exclude={'id'})
        result = await collection.insert_one(department_dict)
        department.id = str(result.inserted_id)
        
        return department
    
    async def update(self, department_id: str, department: Department) -> Optional[Department]:
        """Update a department"""
        database = await db.get_database()
        collection = database[self.COLLECTION_NAME]
        
        department_dict = department.dict(exclude={'id'})
        await collection.update_one(
            {"_id": ObjectId(department_id)},
            {"$set": department_dict}
        )
        
        return await self.get_by_id(department_id)
    
    async def delete(self, department_id: str) -> bool:
        """Delete a department"""
        database = await db.get_database()
        collection = database[self.COLLECTION_NAME]
        
        result = await collection.delete_one({"_id": ObjectId(department_id)})
        return result.deleted_count > 0
