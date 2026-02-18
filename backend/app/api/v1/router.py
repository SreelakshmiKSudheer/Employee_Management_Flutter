from fastapi import APIRouter
from app.api.v1.routes import employee, auth, department

router = APIRouter()

router.include_router(auth.router, prefix="/auth", tags=["auth"])
router.include_router(employee.router, prefix="/employees", tags=["employees"])
router.include_router(department.router, prefix="/departments", tags=["departments"])
