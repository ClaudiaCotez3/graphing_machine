from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field
from .base import BaseSchema, TimestampSchema

class ProjectBase(BaseSchema):
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None
    database_name: str = Field(..., min_length=1, max_length=50)
    package_name: str = Field(..., min_length=1, max_length=100)

class ProjectCreate(ProjectBase):
    pass

class ProjectUpdate(BaseSchema):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = None
    database_name: Optional[str] = Field(None, min_length=1, max_length=50)
    package_name: Optional[str] = Field(None, min_length=1, max_length=100)

class ProjectInDB(ProjectBase, TimestampSchema):
    id: str
    owner_id: str

class ProjectResponse(ProjectBase, TimestampSchema):
    id: str
    owner_id: str
