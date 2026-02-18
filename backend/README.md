# Employee Management System

A FastAPI-based Employee Management System with MongoDB integration.

## Features

- Employee Management (CRUD operations)
- Department Management (CRUD operations)
- User Authentication with JWT
- Email notifications
- RESTful API with FastAPI
- MongoDB as database
- Comprehensive test suite

## Project Structure

```
backend/
├── app/
│   ├── main.py                 # Application entry point
│   ├── core/                   # Core configuration and utilities
│   │   ├── config.py          # Settings and configuration
│   │   ├── security.py        # Authentication & authorization
│   │   ├── dependencies.py    # Dependency injection
│   │   ├── exceptions.py      # Custom exceptions
│   │   └── constants.py       # Application constants
│   ├── api/                    # API routes
│   │   └── v1/
│   │       ├── routes/        # Route handlers
│   │       └── router.py      # Router configuration
│   ├── domain/                 # Domain models and repositories
│   │   ├── models/            # Domain models
│   │   ├── repositories/      # Repository interfaces
│   │   └── schemas/           # Pydantic schemas
│   ├── services/              # Business logic
│   ├── infrastructure/        # Infrastructure implementations
│   │   ├── database/          # Database implementations
│   │   ├── repositories/      # Repository implementations
│   │   └── external/          # External services
│   └── utils/                 # Helper functions
├── tests/                      # Test suite
├── .env                        # Environment variables
├── requirements.txt            # Project dependencies
└── README.md                   # This file
```

## Prerequisites

- Python 3.9+
- MongoDB 4.0+
- pip

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

## Running the Application

Start the development server:
```bash
python -m uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`
API documentation: `http://localhost:8000/docs`

## Running Tests

```bash
pytest
```

## API Endpoints

### Authentication
- `POST /api/v1/auth/login` - Login and get access token
- `POST /api/v1/auth/logout` - Logout

### Employees
- `GET /api/v1/employees` - List all employees
- `GET /api/v1/employees/{id}` - Get employee by ID
- `POST /api/v1/employees` - Create new employee
- `PUT /api/v1/employees/{id}` - Update employee
- `DELETE /api/v1/employees/{id}` - Delete employee

### Departments
- `GET /api/v1/departments` - List all departments
- `GET /api/v1/departments/{id}` - Get department by ID
- `POST /api/v1/departments` - Create new department
- `PUT /api/v1/departments/{id}` - Update department
- `DELETE /api/v1/departments/{id}` - Delete department

## Environment Variables

See `.env` file for configuration options:
- `MONGODB_URI` - MongoDB connection string
- `MONGODB_DATABASE` - Database name
- `SECRET_KEY` - JWT secret key
- `SMTP_SERVER` - Email server (optional)

## Development

### Code Style
Use Black for code formatting:
```bash
black .
```

### Linting
Use Flake8 for linting:
```bash
flake8 .
```

### Type Checking
Use mypy for type checking:
```bash
mypy .
```

## License

This project is licensed under the MIT License.
