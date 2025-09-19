from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field
from .base import BaseSchema

class AttributeBase(BaseSchema):
    name: str = Field(..., min_length=1, max_length=100)
    data_type: str = Field(..., min_length=1, max_length=50)
    column_name: str = Field(..., min_length=1, max_length=100)
    is_primary_key: bool = False
    is_nullable: bool = True
    is_unique: bool = False
    default_value: Optional[str] = None
    max_length: Optional[int] = None
    order_position: int

class AttributeCreate(AttributeBase):
    entity_id: str

class AttributeUpdate(BaseSchema):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    data_type: Optional[str] = Field(None, min_length=1, max_length=50)
    column_name: Optional[str] = Field(None, min_length=1, max_length=100)
    is_primary_key: Optional[bool] = None
    is_nullable: Optional[bool] = None
    is_unique: Optional[bool] = None
    default_value: Optional[str] = None
    max_length: Optional[int] = None
    order_position: Optional[int] = None

class AttributeInDB(AttributeBase):
    id: str
    entity_id: str
    created_at: datetime

class AttributeResponse(AttributeBase):
    id: str
    entity_id: str
    created_at: datetime
