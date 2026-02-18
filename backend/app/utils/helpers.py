from datetime import datetime
from typing import Any, Dict

def format_datetime(dt: datetime) -> str:
    """Format datetime to ISO string"""
    return dt.isoformat() if dt else None

def dict_to_object(data: Dict[str, Any], obj_class):
    """Convert dictionary to object"""
    return obj_class(**data)

def parse_pagination(skip: int = 0, limit: int = 10) -> Dict[str, int]:
    """Parse pagination parameters"""
    return {"skip": skip, "limit": limit}
