from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class VideoCreate(BaseModel):
    title: str
    description: Optional[str] = None
    style: str = "corporate"
    format: str = "landscape"
    duration_seconds: int = 30
    template_id: Optional[int] = None
    script_language: str = "en"
    primary_color: Optional[str] = None
    secondary_color: Optional[str] = None


class VideoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    script_text: Optional[str] = None
    style: Optional[str] = None
    duration_seconds: Optional[int] = None
    primary_color: Optional[str] = None
    secondary_color: Optional[str] = None


class VideoSceneResponse(BaseModel):
    id: int
    scene_number: int
    duration_seconds: float
    narration_text: Optional[str]
    visual_prompt: Optional[str]
    reference_image_url: Optional[str]
    status: str

    class Config:
        from_attributes = True


class VideoResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    source_pdf_url: Optional[str]
    script_text: Optional[str]
    script_language: str
    style: str
    format: str
    duration_seconds: int
    logo_url: Optional[str]
    primary_color: Optional[str]
    secondary_color: Optional[str]
    video_url: Optional[str]
    thumbnail_url: Optional[str]
    status: str
    error_message: Optional[str]
    cost_pkr: Optional[int]
    created_at: datetime
    completed_at: Optional[datetime]
    scenes: List[VideoSceneResponse] = []

    class Config:
        from_attributes = True


class VideoListResponse(BaseModel):
    videos: List[VideoResponse]
    total: int
    page: int
    per_page: int


class ScriptGenerationRequest(BaseModel):
    business_summary: Optional[str] = None
    pdf_content: Optional[str] = None
    language: str = "en"
    style: str = "corporate"
    duration_seconds: int = 30
    industry: Optional[str] = None


class ScriptGenerationResponse(BaseModel):
    script: str
    scenes: List[dict]
    extracted_data: dict


class VideoGenerationRequest(BaseModel):
    video_id: int
