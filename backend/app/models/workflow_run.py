from sqlalchemy import String,Column,ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from uuid import uuid1
from app.core.database import Base
from sqlalchemy.orm import relationship
class WorkflowRun(Base):
    __tablename__="workflow_runs"
    id=Column(UUID(as_uuid=True),primary_key=True,default=uuid1)
    repo_id=Column(UUID(as_uuid=True), ForeignKey("repositories.id"))
    github_run_id=Column(String)
    workflow_name=Column(String)
    status=Column(String)
    conclusion=Column(String)
    branch=Column(String)
    commit_sha=Column(String)
    repository=relationship("Repository",back_populates="workflow_runs")