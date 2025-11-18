from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base import Base
import enum


class UserRole(str, enum.Enum):
    USER = "user"
    ADMIN = "admin"
    ORGANIZATION_ADMIN = "organization_admin"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=False)

    # Business Information
    business_name = Column(String(255))
    ntn_number = Column(String(50))  # National Tax Number
    business_type = Column(String(100))  # manufacturing, agriculture, services, retail
    location = Column(String(255))  # City/District in Sindh
    phone = Column(String(20))

    # Account Status
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)
    role = Column(Enum(UserRole), default=UserRole.USER)

    # Organization (for incubators managing multiple MSMEs)
    organization_id = Column(Integer, ForeignKey("organizations.id"), nullable=True)

    # Credits and Usage
    video_credits = Column(Integer, default=1)  # Start with 1 free demo video

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    last_login = Column(DateTime(timezone=True))

    # Relationships
    videos = relationship("Video", back_populates="user")
    organization = relationship("Organization", back_populates="users")
    payments = relationship("Payment", back_populates="user")
    subscriptions = relationship("Subscription", back_populates="user")
    usage_logs = relationship("UsageLog", back_populates="user")
