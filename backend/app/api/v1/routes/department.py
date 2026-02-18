from fastapi import APIRouter, Depends, status
from typing import List
from app.core.dependencies import get_current_user
from app.domain.schemas.department_schema import DepartmentSchema, CreateDepartmentSchema

router = APIRouter()

@router.get("/", response_model=List[DepartmentSchema])
async def list_departments(current_user: str = Depends(get_current_user)):
    """List all departments"""
    pass

@router.get("/{department_id}", response_model=DepartmentSchema)
async def get_department(department_id: str, current_user: str = Depends(get_current_user)):
    """Get department by ID"""
    pass

@router.post("/", response_model=DepartmentSchema, status_code=status.HTTP_201_CREATED)
async def create_department(department: CreateDepartmentSchema, current_user: str = Depends(get_current_user)):
    """Create a new department"""
    pass

@router.put("/{department_id}", response_model=DepartmentSchema)
async def update_department(department_id: str, department: CreateDepartmentSchema, current_user: str = Depends(get_current_user)):
    """Update a department"""
    pass

@router.delete("/{department_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_department(department_id: str, current_user: str = Depends(get_current_user)):
    """Delete a department"""
    pass
