from typing import List, Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models.project import Project
from schemas.project import ProjectCreate, ProjectUpdate
import uuid

class ProjectService:
    def create_project(self, db: Session, project: ProjectCreate, owner_id: uuid.UUID) -> Project:
        db_project = Project(
            **project.model_dump(),
            owner_id=owner_id
        )
        db.add(db_project)
        db.commit()
        db.refresh(db_project)
        return db_project

    def get_project(self, db: Session, project_id: uuid.UUID) -> Optional[Project]:
        return db.query(Project).filter(Project.id == project_id).first()

    def get_user_projects(self, db: Session, user_id: uuid.UUID) -> List[Project]:
        return db.query(Project).filter(Project.owner_id == user_id).all()

    def update_project(
        self, db: Session, project_id: uuid.UUID, project: ProjectUpdate
    ) -> Optional[Project]:
        db_project = self.get_project(db, project_id)
        if not db_project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )
        
        for field, value in project.model_dump(exclude_unset=True).items():
            setattr(db_project, field, value)

        db.commit()
        db.refresh(db_project)
        return db_project

    def delete_project(self, db: Session, project_id: uuid.UUID) -> bool:
        db_project = self.get_project(db, project_id)
        if not db_project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )
        
        db.delete(db_project)
        db.commit()
        return True
