from fastapi import FastAPI
from app.api.v1.router import router
from app.infrastructure.database.mongodb import db

app = FastAPI(
    title="Employee Management API",
    description="API for managing employees and departments",
    version="1.0.0"
)

app.include_router(router, prefix="/api/v1")

@app.on_event("startup")
async def startup_db_client():
    """Connect to MongoDB on startup"""
    await db.connect()
    print("✓ Connected to MongoDB")

@app.on_event("shutdown")
async def shutdown_db_client():
    """Disconnect from MongoDB on shutdown"""
    await db.disconnect()
    print("✓ Disconnected from MongoDB")

@app.get("/")
def read_root():
    return {"message": "Employee Management API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
