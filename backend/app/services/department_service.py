from typing import List, Optional
from app.domain.models.department import Department
from app.domain.repositories.department_repository import DepartmentRepository

class DepartmentService:
    """Service class for department operations"""
    
    def __init__(self, repository: DepartmentRepository):
        self.repository = repository
    
    async def get_department(self, department_id: str) -> Optional[Department]:
        """Get department by ID"""
        return await self.repository.get_by_id(department_id)
    
    async def get_all_departments(self) -> List[Department]:
        """Get all departments"""
        return await self.repository.get_all()
    
    async def create_department(self, department: Department) -> Department:
        """Create a new department"""
        return await self.repository.create(department)
    
    async def update_department(self, department_id: str, department: Department) -> Optional[Department]:
        """Update a department"""
        return await self.repository.update(department_id, department)
    
    async def delete_department(self, department_id: str) -> bool:
        """Delete a department"""
        return await self.repository.delete(department_id)
