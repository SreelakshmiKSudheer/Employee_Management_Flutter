from fastapi import APIRouter, Depends, status
from typing import List
from app.core.dependencies import get_current_user
from app.domain.schemas.employee_schema import EmployeeSchema, CreateEmployeeSchema

router = APIRouter()

@router.get("/", response_model=List[EmployeeSchema])
async def list_employees(current_user: str = Depends(get_current_user)):
    """List all employees"""
    pass

@router.get("/{employee_id}", response_model=EmployeeSchema)
async def get_employee(employee_id: str, current_user: str = Depends(get_current_user)):
    """Get employee by ID"""
    pass

@router.post("/", response_model=EmployeeSchema, status_code=status.HTTP_201_CREATED)
async def create_employee(employee: CreateEmployeeSchema, current_user: str = Depends(get_current_user)):
    """Create a new employee"""
    pass

@router.put("/{employee_id}", response_model=EmployeeSchema)
async def update_employee(employee_id: str, employee: CreateEmployeeSchema, current_user: str = Depends(get_current_user)):
    """Update an employee"""
    pass

@router.delete("/{employee_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_employee(employee_id: str, current_user: str = Depends(get_current_user)):
    """Delete an employee"""
    pass
