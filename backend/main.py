import os
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import SQLModel, Session, create_engine
from typing import Generator

# 1. Database Configuration
# Note: Using DB_URL to match your variable name
DB_URL = os.getenv("DB_URL", "postgresql://postgres:Chakri9@localhost:5432/db")
engine = create_engine(DB_URL)

def get_session() -> Generator:
    with Session(engine) as session:
        yield session

# 2. FastAPI App Setup
app = FastAPI()

# 3. CORS Configuration
# Since you are local, provide a default if the env var is missing
frontend_url = os.getenv("FRONTEND_URL", "http://localhost:3000")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[frontend_url],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 4. Database Initialization
@app.on_event("startup")
def on_startup():
    # This creates the tables in Postgres based on your SQLModel classes
    SQLModel.metadata.create_all(engine)

# 5. Endpoints
@app.get("/")
def first_call():
    return {"message": "hello"}

@app.get("/health")
async def health_status():
    return {"status": "Healthy"}