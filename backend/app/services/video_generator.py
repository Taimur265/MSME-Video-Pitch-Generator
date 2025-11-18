import asyncio
import httpx
from typing import Dict, Any, List
from datetime import datetime
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from sqlalchemy import select
from app.core.config import settings
from app.models.video import Video, VideoScene, VideoStatus
from app.models.user import User


class VideoGeneratorService:
    """Service for generating videos using Google Veo API."""

    def __init__(self):
        self.api_key = settings.GOOGLE_API_KEY
        self.model = settings.VEO_MODEL

    async def generate_video(self, video_id: int, user_id: int):
        """Generate complete video from script and scenes."""
        # Create a new database session for background task
        engine = create_async_engine(settings.DATABASE_URL)
        async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

        async with async_session() as db:
            try:
                # Get video and user
                video_result = await db.execute(
                    select(Video).where(Video.id == video_id)
                )
                video = video_result.scalar_one_or_none()

                if not video:
                    return

                user_result = await db.execute(
                    select(User).where(User.id == user_id)
                )
                user = user_result.scalar_one_or_none()

                # Update status
                video.status = VideoStatus.GENERATING
                await db.commit()

                # Parse scenes from script if not already done
                if not video.scenes:
                    await self._create_scenes_from_script(video, db)

                # Generate video for each scene
                scene_videos = []
                for scene in video.scenes:
                    scene_url = await self._generate_scene_video(scene)
                    if scene_url:
                        scene_videos.append(scene_url)
                        scene.video_segment_url = scene_url
                        scene.status = VideoStatus.COMPLETED
                    else:
                        scene.status = VideoStatus.FAILED

                await db.commit()

                # Combine scenes into final video
                if scene_videos:
                    final_video_url = await self._combine_scenes(scene_videos, video)
                    video.video_url = final_video_url
                    video.status = VideoStatus.COMPLETED
                    video.completed_at = datetime.utcnow()

                    # Deduct user credits
                    if user.video_credits > 0:
                        user.video_credits -= 1

                    # Calculate cost
                    video.cost_pkr = self._calculate_cost(video.duration_seconds)
                else:
                    video.status = VideoStatus.FAILED
                    video.error_message = "Failed to generate video scenes"

                await db.commit()

            except Exception as e:
                video.status = VideoStatus.FAILED
                video.error_message = str(e)
                await db.commit()
            finally:
                await engine.dispose()

    async def _create_scenes_from_script(self, video: Video, db: AsyncSession):
        """Create scene records from script data."""
        # This would parse the script and create scenes
        # For now, create a simple single scene
        scene = VideoScene(
            video_id=video.id,
            scene_number=1,
            duration_seconds=video.duration_seconds,
            narration_text=video.script_text,
            visual_prompt=self._generate_visual_prompt(video)
        )
        db.add(scene)
        await db.commit()
        await db.refresh(video)

    def _generate_visual_prompt(self, video: Video) -> str:
        """Generate visual prompt for video generation."""
        style_prompts = {
            "corporate": "Professional corporate video with clean modern aesthetic, office environment, business professionals, smooth camera movements",
            "dynamic": "Dynamic energetic video with vibrant colors, fast-paced transitions, modern graphics, upbeat atmosphere",
            "storytelling": "Cinematic storytelling video with warm lighting, human elements, emotional scenes, narrative flow",
            "minimal": "Minimalist video with clean backgrounds, simple typography, elegant transitions, focused messaging"
        }

        base_prompt = style_prompts.get(video.style, style_prompts["corporate"])

        if video.extracted_content:
            business_name = video.extracted_content.get("business_name", "")
            product = video.extracted_content.get("product_or_service", "")
            if business_name or product:
                base_prompt += f". Featuring {business_name} {product}".strip()

        return base_prompt

    async def _generate_scene_video(self, scene: VideoScene) -> str:
        """Generate video for a single scene using Veo API."""
        if not self.api_key:
            # Return placeholder URL for testing
            return f"https://storage.example.com/placeholder_scene_{scene.id}.mp4"

        try:
            # Veo API call
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"https://generativelanguage.googleapis.com/v1beta/models/{self.model}:generateVideo",
                    headers={
                        "Content-Type": "application/json",
                        "x-goog-api-key": self.api_key
                    },
                    json={
                        "prompt": scene.visual_prompt,
                        "duration_seconds": scene.duration_seconds,
                        "aspect_ratio": "16:9"
                    },
                    timeout=300  # 5 minutes timeout
                )

                if response.status_code == 200:
                    result = response.json()
                    return result.get("video_url", "")
                else:
                    print(f"Veo API error: {response.text}")
                    return ""

        except Exception as e:
            print(f"Error generating scene video: {e}")
            return ""

    async def _combine_scenes(self, scene_urls: List[str], video: Video) -> str:
        """Combine multiple scene videos into final video."""
        # In production, this would use FFmpeg or a video processing service
        # For now, return the first scene URL as placeholder
        if scene_urls:
            return scene_urls[0]
        return ""

    def _calculate_cost(self, duration_seconds: int) -> int:
        """Calculate cost in PKR based on video duration."""
        if duration_seconds <= 30:
            return settings.PRICE_PER_VIDEO_SHORT
        elif duration_seconds <= 60:
            return settings.PRICE_PER_VIDEO_MEDIUM
        else:
            return settings.PRICE_PER_VIDEO_LONG

    async def get_generation_status(self, video_id: int) -> Dict[str, Any]:
        """Get current status of video generation."""
        engine = create_async_engine(settings.DATABASE_URL)
        async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

        async with async_session() as db:
            result = await db.execute(
                select(Video).where(Video.id == video_id)
            )
            video = result.scalar_one_or_none()

            if not video:
                return {"error": "Video not found"}

            return {
                "video_id": video.id,
                "status": video.status,
                "video_url": video.video_url,
                "error_message": video.error_message,
                "completed_at": video.completed_at.isoformat() if video.completed_at else None
            }
        await engine.dispose()
