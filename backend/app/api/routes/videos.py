from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from typing import Optional
from app.db.base import get_db
from app.models.video import Video, VideoStatus
from app.models.user import User
from app.schemas.video import (
    VideoCreate, VideoUpdate, VideoResponse, VideoListResponse,
    ScriptGenerationRequest, ScriptGenerationResponse, VideoGenerationRequest
)
from app.core.security import get_current_user_id
from app.services.pdf_extractor import PDFExtractorService
from app.services.script_generator import ScriptGeneratorService
from app.services.video_generator import VideoGeneratorService

router = APIRouter()


@router.post("", response_model=VideoResponse, status_code=status.HTTP_201_CREATED)
async def create_video(
    video_data: VideoCreate,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Create a new video project."""
    # Check user credits
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if user.video_credits <= 0:
        raise HTTPException(
            status_code=status.HTTP_402_PAYMENT_REQUIRED,
            detail="Insufficient video credits"
        )

    video = Video(
        user_id=user_id,
        title=video_data.title,
        description=video_data.description,
        style=video_data.style,
        format=video_data.format,
        duration_seconds=video_data.duration_seconds,
        template_id=video_data.template_id,
        script_language=video_data.script_language,
        primary_color=video_data.primary_color,
        secondary_color=video_data.secondary_color,
        status=VideoStatus.DRAFT
    )

    db.add(video)
    await db.commit()
    await db.refresh(video)

    return video


@router.get("", response_model=VideoListResponse)
async def list_videos(
    page: int = 1,
    per_page: int = 10,
    status: Optional[str] = None,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """List user's videos."""
    query = select(Video).where(Video.user_id == user_id)

    if status:
        query = query.where(Video.status == status)

    # Get total count
    count_result = await db.execute(query)
    total = len(count_result.scalars().all())

    # Paginate
    query = query.options(selectinload(Video.scenes))
    query = query.offset((page - 1) * per_page).limit(per_page)
    query = query.order_by(Video.created_at.desc())

    result = await db.execute(query)
    videos = result.scalars().all()

    return VideoListResponse(
        videos=videos,
        total=total,
        page=page,
        per_page=per_page
    )


@router.get("/{video_id}", response_model=VideoResponse)
async def get_video(
    video_id: int,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Get video details."""
    query = select(Video).where(
        Video.id == video_id,
        Video.user_id == user_id
    ).options(selectinload(Video.scenes))

    result = await db.execute(query)
    video = result.scalar_one_or_none()

    if not video:
        raise HTTPException(status_code=404, detail="Video not found")

    return video


@router.patch("/{video_id}", response_model=VideoResponse)
async def update_video(
    video_id: int,
    video_data: VideoUpdate,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Update video details."""
    result = await db.execute(
        select(Video).where(Video.id == video_id, Video.user_id == user_id)
    )
    video = result.scalar_one_or_none()

    if not video:
        raise HTTPException(status_code=404, detail="Video not found")

    update_data = video_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(video, field, value)

    await db.commit()
    await db.refresh(video)

    return video


@router.delete("/{video_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_video(
    video_id: int,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Delete a video."""
    result = await db.execute(
        select(Video).where(Video.id == video_id, Video.user_id == user_id)
    )
    video = result.scalar_one_or_none()

    if not video:
        raise HTTPException(status_code=404, detail="Video not found")

    await db.delete(video)
    await db.commit()


@router.post("/{video_id}/upload-pdf")
async def upload_pdf(
    video_id: int,
    file: UploadFile = File(...),
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Upload PDF feasibility report for a video."""
    # Validate file type
    if not file.filename.lower().endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")

    result = await db.execute(
        select(Video).where(Video.id == video_id, Video.user_id == user_id)
    )
    video = result.scalar_one_or_none()

    if not video:
        raise HTTPException(status_code=404, detail="Video not found")

    # Extract content from PDF
    pdf_service = PDFExtractorService()
    content = await file.read()
    extracted_data = await pdf_service.extract_content(content)

    # Update video
    video.extracted_content = extracted_data
    video.status = VideoStatus.PROCESSING

    await db.commit()

    return {"message": "PDF uploaded and processed", "extracted_data": extracted_data}


@router.post("/{video_id}/generate-script", response_model=ScriptGenerationResponse)
async def generate_script(
    video_id: int,
    request: ScriptGenerationRequest,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Generate video script using Claude API."""
    result = await db.execute(
        select(Video).where(Video.id == video_id, Video.user_id == user_id)
    )
    video = result.scalar_one_or_none()

    if not video:
        raise HTTPException(status_code=404, detail="Video not found")

    script_service = ScriptGeneratorService()

    # Use extracted content if available, otherwise use provided summary
    content = request.business_summary or str(video.extracted_content or "")

    script_data = await script_service.generate_script(
        content=content,
        language=request.language,
        style=request.style,
        duration=request.duration_seconds,
        industry=request.industry
    )

    # Update video with generated script
    video.script_text = script_data["script"]
    video.script_language = request.language

    await db.commit()

    return ScriptGenerationResponse(
        script=script_data["script"],
        scenes=script_data["scenes"],
        extracted_data=script_data.get("extracted_data", {})
    )


@router.post("/{video_id}/generate", status_code=status.HTTP_202_ACCEPTED)
async def generate_video(
    video_id: int,
    background_tasks: BackgroundTasks,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Start video generation process."""
    result = await db.execute(
        select(Video).where(Video.id == video_id, Video.user_id == user_id)
    )
    video = result.scalar_one_or_none()

    if not video:
        raise HTTPException(status_code=404, detail="Video not found")

    if not video.script_text:
        raise HTTPException(status_code=400, detail="Video script is required")

    # Check user credits
    user_result = await db.execute(select(User).where(User.id == user_id))
    user = user_result.scalar_one_or_none()

    if user.video_credits <= 0:
        raise HTTPException(
            status_code=status.HTTP_402_PAYMENT_REQUIRED,
            detail="Insufficient video credits"
        )

    # Update status
    video.status = VideoStatus.GENERATING
    await db.commit()

    # Start video generation in background
    video_service = VideoGeneratorService()
    background_tasks.add_task(
        video_service.generate_video,
        video_id=video_id,
        user_id=user_id
    )

    return {"message": "Video generation started", "video_id": video_id}


@router.post("/{video_id}/upload-logo")
async def upload_logo(
    video_id: int,
    file: UploadFile = File(...),
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Upload logo for video branding."""
    allowed_extensions = ['.png', '.jpg', '.jpeg', '.webp']
    if not any(file.filename.lower().endswith(ext) for ext in allowed_extensions):
        raise HTTPException(status_code=400, detail="Invalid image format")

    result = await db.execute(
        select(Video).where(Video.id == video_id, Video.user_id == user_id)
    )
    video = result.scalar_one_or_none()

    if not video:
        raise HTTPException(status_code=404, detail="Video not found")

    # TODO: Upload to cloud storage and update video.logo_url
    return {"message": "Logo uploaded successfully"}


@router.post("/{video_id}/upload-reference-image")
async def upload_reference_image(
    video_id: int,
    scene_number: int,
    file: UploadFile = File(...),
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Upload reference image for a specific scene."""
    allowed_extensions = ['.png', '.jpg', '.jpeg', '.webp']
    if not any(file.filename.lower().endswith(ext) for ext in allowed_extensions):
        raise HTTPException(status_code=400, detail="Invalid image format")

    result = await db.execute(
        select(Video).where(Video.id == video_id, Video.user_id == user_id)
    )
    video = result.scalar_one_or_none()

    if not video:
        raise HTTPException(status_code=404, detail="Video not found")

    # TODO: Upload to cloud storage and update scene reference_image_url
    return {"message": "Reference image uploaded successfully"}
