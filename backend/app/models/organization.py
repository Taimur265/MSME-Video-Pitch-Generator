from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base import Base


class Organization(Base):
    __tablename__ = "organizations"

    id = Column(Integer, primary_key=True, index=True)

    # Organization Information
    name = Column(String(255), nullable=False)
    description = Column(Text)
    organization_type = Column(String(100))  # incubator, bank, development_org

    # Contact
    contact_email = Column(String(255))
    contact_phone = Column(String(20))
    address = Column(Text)

    # Branding
    logo_url = Column(String(500))

    # Subscription
    subscription_tier = Column(String(50))  # basic, professional, enterprise
    monthly_video_quota = Column(Integer, default=10)
    videos_used_this_month = Column(Integer, default=0)

    # Status
    is_active = Column(Boolean, default=True)

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    users = relationship("User", back_populates="organization")
