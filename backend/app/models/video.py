from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, ForeignKey, Enum, JSON, Float
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base import Base
import enum


class VideoStatus(str, enum.Enum):
    DRAFT = "draft"
    PROCESSING = "processing"
    GENERATING = "generating"
    COMPLETED = "completed"
    FAILED = "failed"


class VideoStyle(str, enum.Enum):
    CORPORATE = "corporate"
    DYNAMIC = "dynamic"
    STORYTELLING = "storytelling"
    MINIMAL = "minimal"


class VideoFormat(str, enum.Enum):
    LANDSCAPE = "landscape"  # 16:9
    PORTRAIT = "portrait"  # 9:16 for TikTok/Reels
    SQUARE = "square"  # 1:1 for Instagram


class Video(Base):
    __tablename__ = "videos"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # Video Information
    title = Column(String(255), nullable=False)
    description = Column(Text)

    # Source Content
    source_pdf_url = Column(String(500))  # Original uploaded PDF
    extracted_content = Column(JSON)  # Structured data from PDF

    # Script
    script_text = Column(Text)
    script_language = Column(String(10), default="en")  # en or ur

    # Video Configuration
    style = Column(Enum(VideoStyle), default=VideoStyle.CORPORATE)
    format = Column(Enum(VideoFormat), default=VideoFormat.LANDSCAPE)
    duration_seconds = Column(Integer, default=30)

    # Branding
    logo_url = Column(String(500))
    primary_color = Column(String(7))  # Hex color
    secondary_color = Column(String(7))

    # Template
    template_id = Column(Integer, ForeignKey("video_templates.id"))

    # Generated Video
    video_url = Column(String(500))
    thumbnail_url = Column(String(500))

    # Processing
    status = Column(Enum(VideoStatus), default=VideoStatus.DRAFT)
    error_message = Column(Text)
    generation_time_seconds = Column(Float)

    # Cost
    cost_pkr = Column(Integer)
    api_cost_usd = Column(Float)

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    completed_at = Column(DateTime(timezone=True))

    # Relationships
    user = relationship("User", back_populates="videos")
    template = relationship("VideoTemplate", back_populates="videos")
    scenes = relationship("VideoScene", back_populates="video", cascade="all, delete-orphan")


class VideoTemplate(Base):
    __tablename__ = "video_templates"

    id = Column(Integer, primary_key=True, index=True)

    # Template Information
    name = Column(String(255), nullable=False)
    description = Column(Text)
    industry = Column(String(100))  # manufacturing, agriculture, services, retail

    # Template Configuration
    style = Column(Enum(VideoStyle), default=VideoStyle.CORPORATE)
    scene_prompts = Column(JSON)  # List of scene prompt templates
    default_duration = Column(Integer, default=30)

    # Preview
    preview_image_url = Column(String(500))
    preview_video_url = Column(String(500))

    # Status
    is_active = Column(Boolean, default=True)
    is_premium = Column(Boolean, default=False)

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    videos = relationship("Video", back_populates="template")


class VideoScene(Base):
    __tablename__ = "video_scenes"

    id = Column(Integer, primary_key=True, index=True)
    video_id = Column(Integer, ForeignKey("videos.id"), nullable=False)

    # Scene Information
    scene_number = Column(Integer, nullable=False)
    duration_seconds = Column(Float, default=5)

    # Content
    narration_text = Column(Text)
    visual_prompt = Column(Text)
    reference_image_url = Column(String(500))

    # Generated Content
    audio_url = Column(String(500))
    video_segment_url = Column(String(500))

    # Status
    status = Column(Enum(VideoStatus), default=VideoStatus.DRAFT)

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    video = relationship("Video", back_populates="scenes")
