from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class TemplateResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    industry: Optional[str]
    style: str
    default_duration: int
    preview_image_url: Optional[str]
    preview_video_url: Optional[str]
    is_premium: bool

    class Config:
        from_attributes = True
