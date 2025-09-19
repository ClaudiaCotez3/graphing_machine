from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field
from .base import BaseSchema
from ..models.relationship import RelationshipType

class RelationshipBase(BaseSchema):
    relationship_type: RelationshipType
    source_cardinality: str = Field(..., min_length=1, max_length=20)
    target_cardinality: str = Field(..., min_length=1, max_length=20)
    source_attribute_name: str = Field(..., min_length=1, max_length=100)
    target_attribute_name: str = Field(..., min_length=1, max_length=100)
    is_bidirectional: bool = True

class RelationshipCreate(RelationshipBase):
    source_entity_id: str
    target_entity_id: str

class RelationshipUpdate(BaseSchema):
    relationship_type: Optional[RelationshipType] = None
    source_cardinality: Optional[str] = Field(None, min_length=1, max_length=20)
    target_cardinality: Optional[str] = Field(None, min_length=1, max_length=20)
    source_attribute_name: Optional[str] = Field(None, min_length=1, max_length=100)
    target_attribute_name: Optional[str] = Field(None, min_length=1, max_length=100)
    is_bidirectional: Optional[bool] = None

class RelationshipInDB(RelationshipBase):
    id: str
    source_entity_id: str
    target_entity_id: str
    created_at: datetime

class RelationshipResponse(RelationshipBase):
    id: str
    source_entity_id: str
    target_entity_id: str
    created_at: datetime
