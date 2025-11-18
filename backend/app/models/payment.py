from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Enum, Float
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base import Base
import enum


class PaymentStatus(str, enum.Enum):
    PENDING = "pending"
    COMPLETED = "completed"
    FAILED = "failed"
    REFUNDED = "refunded"


class PaymentMethod(str, enum.Enum):
    JAZZCASH = "jazzcash"
    EASYPAISA = "easypaisa"
    STRIPE = "stripe"
    BANK_TRANSFER = "bank_transfer"


class SubscriptionTier(str, enum.Enum):
    FREE = "free"
    BASIC = "basic"  # PKR 8,000/month for 10 videos
    PROFESSIONAL = "professional"  # PKR 15,000/month for 25 videos
    ENTERPRISE = "enterprise"  # Custom pricing


class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # Payment Information
    amount_pkr = Column(Integer, nullable=False)
    payment_method = Column(Enum(PaymentMethod))

    # Transaction Details
    transaction_id = Column(String(255), unique=True)
    gateway_response = Column(Text)

    # Purpose
    payment_type = Column(String(50))  # video_purchase, subscription, credits
    video_id = Column(Integer, ForeignKey("videos.id"), nullable=True)
    credits_purchased = Column(Integer)

    # Status
    status = Column(Enum(PaymentStatus), default=PaymentStatus.PENDING)

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    completed_at = Column(DateTime(timezone=True))

    # Relationships
    user = relationship("User", back_populates="payments")


class Subscription(Base):
    __tablename__ = "subscriptions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # Subscription Details
    tier = Column(Enum(SubscriptionTier), default=SubscriptionTier.FREE)
    monthly_video_quota = Column(Integer, default=1)
    videos_used_this_month = Column(Integer, default=0)

    # Pricing
    monthly_price_pkr = Column(Integer, default=0)

    # Billing
    start_date = Column(DateTime(timezone=True))
    end_date = Column(DateTime(timezone=True))
    next_billing_date = Column(DateTime(timezone=True))

    # Status
    is_active = Column(Boolean, default=True)
    auto_renew = Column(Boolean, default=True)

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    user = relationship("User", back_populates="subscriptions")


from sqlalchemy import Boolean
