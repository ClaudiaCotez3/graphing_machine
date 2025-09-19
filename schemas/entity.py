from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field
from .base import BaseSchema, TimestampSchema
from .attribute import AttributeResponse

class EntityBase(BaseSchema):
    name: str = Field(..., min_length=1, max_length=100)
    table_name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None
    position_x: int = Field(default=0)
    position_y: int = Field(default=0)

class EntityCreate(EntityBase):
    project_id: str

class EntityUpdate(BaseSchema):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    table_name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = None
    position_x: Optional[int] = None
    position_y: Optional[int] = None

class EntityInDB(EntityBase, TimestampSchema):
    id: str
    project_id: str

class EntityResponse(EntityBase, TimestampSchema):
    id: str
    project_id: str
    attributes: List[AttributeResponse] = []
