from typing import List, Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models.entity import Entity
from schemas.entity import EntityCreate, EntityUpdate
import uuid

class EntityService:
    def create_entity(self, db: Session, entity: EntityCreate) -> Entity:
        db_entity = Entity(**entity.model_dump())
        db.add(db_entity)
        db.commit()
        db.refresh(db_entity)
        return db_entity

    def get_entity(self, db: Session, entity_id: uuid.UUID) -> Optional[Entity]:
        return db.query(Entity).filter(Entity.id == entity_id).first()

    def get_project_entities(self, db: Session, project_id: uuid.UUID) -> List[Entity]:
        return db.query(Entity).filter(Entity.project_id == project_id).all()

    def update_entity(
        self, db: Session, entity_id: uuid.UUID, entity: EntityUpdate
    ) -> Optional[Entity]:
        db_entity = self.get_entity(db, entity_id)
        if not db_entity:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Entity not found"
            )
        
        for field, value in entity.model_dump(exclude_unset=True).items():
            setattr(db_entity, field, value)

        db.commit()
        db.refresh(db_entity)
        return db_entity

    def delete_entity(self, db: Session, entity_id: uuid.UUID) -> bool:
        db_entity = self.get_entity(db, entity_id)
        if not db_entity:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Entity not found"
            )
        
        db.delete(db_entity)
        db.commit()
        return True
