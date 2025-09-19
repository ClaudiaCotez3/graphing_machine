from models.base import Base

# Import all models here for Alembic to detect them
from models.user import User
from models.project import Project
from models.project_collaborator import ProjectCollaborator
from models.entity import Entity
from models.attribute import Attribute
from models.relationship import Relationship
