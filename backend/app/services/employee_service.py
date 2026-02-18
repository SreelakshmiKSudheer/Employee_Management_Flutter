from typing import List, Optional
from app.domain.models.employee import Employee
from app.domain.repositories.employee_repository import EmployeeRepository

class EmployeeService:
    """Service class for employee operations"""
    
    def __init__(self, repository: EmployeeRepository):
        self.repository = repository
    
    async def get_employee(self, employee_id: str) -> Optional[Employee]:
        """Get employee by ID"""
        return await self.repository.get_by_id(employee_id)
    
    async def get_all_employees(self) -> List[Employee]:
        """Get all employees"""
        return await self.repository.get_all()
    
    async def create_employee(self, employee: Employee) -> Employee:
        """Create a new employee"""
        return await self.repository.create(employee)
    
    async def update_employee(self, employee_id: str, employee: Employee) -> Optional[Employee]:
        """Update an employee"""
        return await self.repository.update(employee_id, employee)
    
    async def delete_employee(self, employee_id: str) -> bool:
        """Delete an employee"""
        return await self.repository.delete(employee_id)
