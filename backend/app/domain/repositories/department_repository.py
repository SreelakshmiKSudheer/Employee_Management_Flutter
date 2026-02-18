from abc import ABC, abstractmethod
from typing import List, Optional
from app.domain.models.department import Department

class DepartmentRepository(ABC):
    """Abstract base class for department repository"""
    
    @abstractmethod
    async def get_by_id(self, department_id: str) -> Optional[Department]:
        """Get department by ID"""
        pass
    
    @abstractmethod
    async def get_all(self) -> List[Department]:
        """Get all departments"""
        pass
    
    @abstractmethod
    async def create(self, department: Department) -> Department:
        """Create a new department"""
        pass
    
    @abstractmethod
    async def update(self, department_id: str, department: Department) -> Optional[Department]:
        """Update a department"""
        pass
    
    @abstractmethod
    async def delete(self, department_id: str) -> bool:
        """Delete a department"""
        pass
