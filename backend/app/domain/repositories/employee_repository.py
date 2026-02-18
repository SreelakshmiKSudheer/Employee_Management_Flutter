from abc import ABC, abstractmethod
from typing import List, Optional
from app.domain.models.employee import Employee

class EmployeeRepository(ABC):
    """Abstract base class for employee repository"""
    
    @abstractmethod
    async def get_by_id(self, employee_id: str) -> Optional[Employee]:
        """Get employee by ID"""
        pass
    
    @abstractmethod
    async def get_all(self) -> List[Employee]:
        """Get all employees"""
        pass
    
    @abstractmethod
    async def create(self, employee: Employee) -> Employee:
        """Create a new employee"""
        pass
    
    @abstractmethod
    async def update(self, employee_id: str, employee: Employee) -> Optional[Employee]:
        """Update an employee"""
        pass
    
    @abstractmethod
    async def delete(self, employee_id: str) -> bool:
        """Delete an employee"""
        pass
