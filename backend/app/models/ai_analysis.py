from sqlalchemy import Text, Column,ForeignKey,Float
from sqlalchemy.orm import relationship
from app.core.database import Base
from sqlalchemy.dialects.postgresql import UUID

class AIAnalysis(Base):
    __tablename__="ai_analysis"
    id=Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    workflow_run_id=Column(UUID(as_uuid=True),ForeignKey("workflow_runs.id"))
    failure_reason=Column(Text)
    suggested_fix=Column(Text)
    raw_response=Column(Text)
    confidence_score=Column(Float)