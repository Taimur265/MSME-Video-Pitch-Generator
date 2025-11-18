from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import Optional, List
from app.db.base import get_db
from app.models.video import VideoTemplate
from app.schemas.template import TemplateResponse

router = APIRouter()


@router.get("", response_model=List[TemplateResponse])
async def list_templates(
    industry: Optional[str] = None,
    style: Optional[str] = None,
    db: AsyncSession = Depends(get_db)
):
    """List available video templates."""
    query = select(VideoTemplate).where(VideoTemplate.is_active == True)

    if industry:
        query = query.where(VideoTemplate.industry == industry)
    if style:
        query = query.where(VideoTemplate.style == style)

    result = await db.execute(query)
    templates = result.scalars().all()

    return templates


@router.get("/{template_id}", response_model=TemplateResponse)
async def get_template(
    template_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Get template details."""
    result = await db.execute(
        select(VideoTemplate).where(VideoTemplate.id == template_id)
    )
    template = result.scalar_one_or_none()

    if not template:
        raise HTTPException(status_code=404, detail="Template not found")

    return template
