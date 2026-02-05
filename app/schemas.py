from pydantic import BaseModel
from typing import Optional
from datetime import datetime

# Base schema (shared fields)
class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    status: Optional[str] = "pending"


# Schema for creating a task
class TaskCreate(TaskBase):
    pass


# Schema for updating a task
class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None


# Schema for response (what API returns)
class TaskResponse(TaskBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True
