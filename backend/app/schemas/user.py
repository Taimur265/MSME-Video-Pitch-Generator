from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


class UserCreate(BaseModel):
    email: EmailStr
    password: str
    full_name: str
    business_name: Optional[str] = None
    ntn_number: Optional[str] = None
    business_type: Optional[str] = None
    location: Optional[str] = None
    phone: Optional[str] = None


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    business_name: Optional[str] = None
    ntn_number: Optional[str] = None
    business_type: Optional[str] = None
    location: Optional[str] = None
    phone: Optional[str] = None


class UserResponse(BaseModel):
    id: int
    email: str
    full_name: str
    business_name: Optional[str]
    ntn_number: Optional[str]
    business_type: Optional[str]
    location: Optional[str]
    phone: Optional[str]
    is_active: bool
    is_verified: bool
    video_credits: int
    created_at: datetime

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
