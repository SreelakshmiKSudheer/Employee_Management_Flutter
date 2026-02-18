"""
Script to seed sample data into MongoDB
"""
import asyncio
from datetime import datetime
from pymongo import MongoClient
from app.core.config import settings
from app.core.security import get_password_hash

def seed_database():
    """Create sample data in MongoDB"""
    
    # Connect to MongoDB
    client = MongoClient(settings.MONGODB_URI)
    db = client[settings.MONGODB_DATABASE]
    
    try:
        # Clear existing data
        db.departments.delete_many({})
        db.employees.delete_many({})
        db.users.delete_many({})
        
        print("✓ Cleared existing data")
        
        # Insert sample departments
        departments = [
            {
                "_id": "dept_001",
                "name": "Engineering",
                "description": "Software Development Department",
                "created_at": datetime.utcnow(),
                "updated_at": datetime.utcnow()
            },
            {
                "_id": "dept_002",
                "name": "Human Resources",
                "description": "HR and Recruitment Department",
                "created_at": datetime.utcnow(),
                "updated_at": datetime.utcnow()
            },
            {
                "_id": "dept_003",
                "name": "Finance",
                "description": "Finance and Accounting Department",
                "created_at": datetime.utcnow(),
                "updated_at": datetime.utcnow()
            },
            {
                "_id": "dept_004",
                "name": "Marketing",
                "description": "Marketing and Sales Department",
                "created_at": datetime.utcnow(),
                "updated_at": datetime.utcnow()
            }
        ]
        
        db.departments.insert_many(departments)
        print(f"✓ Inserted {len(departments)} departments")
        
        # Insert sample employees
        employees = [
            {
                "_id": "emp_001",
                "first_name": "John",
                "last_name": "Doe",
                "email": "john.doe@company.com",
                "phone": "+1-555-0101",
                "department_id": "dept_001",
                "position": "Senior Software Engineer",
                "hire_date": datetime(2020, 3, 15),
                "salary": 120000.00,
                "status": "active",
                "created_at": datetime.utcnow(),
                "updated_at": datetime.utcnow()
            },
            {
                "_id": "emp_002",
                "first_name": "Jane",
                "last_name": "Smith",
                "email": "jane.smith@company.com",
                "phone": "+1-555-0102",
                "department_id": "dept_001",
                "position": "Software Engineer",
                "hire_date": datetime(2021, 6, 20),
                "salary": 95000.00,
                "status": "active",
                "created_at": datetime.utcnow(),
                "updated_at": datetime.utcnow()
            },
            {
                "_id": "emp_003",
                "first_name": "Robert",
                "last_name": "Johnson",
                "email": "robert.johnson@company.com",
                "phone": "+1-555-0103",
                "department_id": "dept_002",
                "position": "HR Manager",
                "hire_date": datetime(2019, 1, 10),
                "salary": 85000.00,
                "status": "active",
                "created_at": datetime.utcnow(),
                "updated_at": datetime.utcnow()
            },
            {
                "_id": "emp_004",
                "first_name": "Sarah",
                "last_name": "Williams",
                "email": "sarah.williams@company.com",
                "phone": "+1-555-0104",
                "department_id": "dept_003",
                "position": "Financial Analyst",
                "hire_date": datetime(2021, 9, 5),
                "salary": 75000.00,
                "status": "active",
                "created_at": datetime.utcnow(),
                "updated_at": datetime.utcnow()
            },
            {
                "_id": "emp_005",
                "first_name": "Michael",
                "last_name": "Brown",
                "email": "michael.brown@company.com",
                "phone": "+1-555-0105",
                "department_id": "dept_004",
                "position": "Marketing Manager",
                "hire_date": datetime(2020, 11, 8),
                "salary": 80000.00,
                "status": "active",
                "created_at": datetime.utcnow(),
                "updated_at": datetime.utcnow()
            },
            {
                "_id": "emp_006",
                "first_name": "Emily",
                "last_name": "Davis",
                "email": "emily.davis@company.com",
                "phone": "+1-555-0106",
                "department_id": "dept_001",
                "position": "DevOps Engineer",
                "hire_date": datetime(2022, 2, 14),
                "salary": 110000.00,
                "status": "active",
                "created_at": datetime.utcnow(),
                "updated_at": datetime.utcnow()
            }
        ]
        
        db.employees.insert_many(employees)
        print(f"✓ Inserted {len(employees)} employees")
        
        # Insert sample users (for authentication)
        users = [
            {
                "_id": "user_001",
                "username": "admin",
                "email": "admin@company.com",
                "hashed_password": get_password_hash("admin123"),
                "full_name": "Administrator",
                "is_active": True,
                "role": "admin",
                "created_at": datetime.utcnow(),
                "updated_at": datetime.utcnow()
            },
            {
                "_id": "user_002",
                "username": "john.doe",
                "email": "john.doe@company.com",
                "hashed_password": get_password_hash("password123"),
                "full_name": "John Doe",
                "is_active": True,
                "role": "user",
                "created_at": datetime.utcnow(),
                "updated_at": datetime.utcnow()
            },
            {
                "_id": "user_003",
                "username": "jane.smith",
                "email": "jane.smith@company.com",
                "hashed_password": get_password_hash("password123"),
                "full_name": "Jane Smith",
                "is_active": True,
                "role": "user",
                "created_at": datetime.utcnow(),
                "updated_at": datetime.utcnow()
            }
        ]
        
        db.users.insert_many(users)
        print(f"✓ Inserted {len(users)} users")
        
        # Create indexes
        db.departments.create_index("name")
        db.employees.create_index("email")
        db.employees.create_index("department_id")
        db.users.create_index("username")
        db.users.create_index("email")
        print("✓ Created database indexes")
        
        print("\n✅ Database seeded successfully!")
        print("\nSample Users:")
        print("  Username: admin     | Password: admin123")
        print("  Username: john.doe  | Password: password123")
        print("  Username: jane.smith| Password: password123")
        
    except Exception as e:
        print(f"❌ Error seeding database: {e}")
    finally:
        client.close()

if __name__ == "__main__":
    seed_database()
