from sqlalchemy import Column, String, ForeignKey,Boolean
from sqlalchemy.dialects.postgresql import UUID
from uuid import uuid1
from app.core.database import Base
from sqlalchemy.orm import relationship

class Repository(Base):
    __tablename__="repositories"
    id=Column(UUID(as_uuid=True), primary_key=True, default=uuid1)
    user_id=Column(UUID(as_uuid=True), ForeignKey("users.id"))
    github_repo_id=Column(String)
    repo_name=Column(String)
    full_name=Column(String)
    isActive=Column(Boolean,default=True)
    owner=relationship("User",back_populates="repositories")
    workflow_runs=relationship("WorkflowRun",back_populates="repository")