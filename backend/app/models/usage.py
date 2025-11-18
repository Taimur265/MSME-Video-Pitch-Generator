from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Float, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base import Base


class UsageLog(Base):
    __tablename__ = "usage_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # Action Information
    action_type = Column(String(50), nullable=False)  # video_created, pdf_uploaded, script_generated

    # Resource Reference
    video_id = Column(Integer, ForeignKey("videos.id"), nullable=True)

    # API Usage
    api_name = Column(String(50))  # claude, veo, storage
    tokens_used = Column(Integer)
    api_cost_usd = Column(Float)

    # Details
    details = Column(JSON)

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    user = relationship("User", back_populates="usage_logs")
