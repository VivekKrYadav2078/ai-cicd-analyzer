from sqlalchemy import Column, String, Integer, Float, JSON, DateTime, ForeignKey, Boolean
from sqlalchemy.dialects.postgresql import UUID
from uuid import uuid1
from sqlalchemy.orm import relationship
from app.core.database import Base

class User(Base):
    __tablename__="users"
    id=Column(UUID(as_uuid=True), primary_key=True, default=uuid1)
    email=Column(String,unique=True,nullable=False)
    name=Column(String)
    github_user_id=Column(String,unique=True,nullable=False)
    repositories=relationship("Repository",back_populates="owner")