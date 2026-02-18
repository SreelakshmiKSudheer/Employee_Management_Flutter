from typing import List, Optional
from bson import ObjectId
from app.domain.models.employee import Employee
from app.domain.repositories.employee_repository import EmployeeRepository
from app.infrastructure.database.mongodb import db

class EmployeeRepositoryImpl(EmployeeRepository):
    """MongoDB implementation of EmployeeRepository"""
    
    COLLECTION_NAME = "employees"
    
    async def get_by_id(self, employee_id: str) -> Optional[Employee]:
        """Get employee by ID"""
        database = await db.get_database()
        collection = database[self.COLLECTION_NAME]
        employee_doc = await collection.find_one({"_id": ObjectId(employee_id)})
        
        if employee_doc:
            employee_doc['id'] = str(employee_doc['_id'])
            return Employee(**employee_doc)
        return None
    
    async def get_all(self) -> List[Employee]:
        """Get all employees"""
        database = await db.get_database()
        collection = database[self.COLLECTION_NAME]
        employees = []
        
        async for employee_doc in collection.find():
            employee_doc['id'] = str(employee_doc['_id'])
            employees.append(Employee(**employee_doc))
        
        return employees
    
    async def create(self, employee: Employee) -> Employee:
        """Create a new employee"""
        database = await db.get_database()
        collection = database[self.COLLECTION_NAME]
        
        employee_dict = employee.dict(exclude={'id'})
        result = await collection.insert_one(employee_dict)
        employee.id = str(result.inserted_id)
        
        return employee
    
    async def update(self, employee_id: str, employee: Employee) -> Optional[Employee]:
        """Update an employee"""
        database = await db.get_database()
        collection = database[self.COLLECTION_NAME]
        
        employee_dict = employee.dict(exclude={'id'})
        await collection.update_one(
            {"_id": ObjectId(employee_id)},
            {"$set": employee_dict}
        )
        
        return await self.get_by_id(employee_id)
    
    async def delete(self, employee_id: str) -> bool:
        """Delete an employee"""
        database = await db.get_database()
        collection = database[self.COLLECTION_NAME]
        
        result = await collection.delete_one({"_id": ObjectId(employee_id)})
        return result.deleted_count > 0
