from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.database.session import get_db
from app.models import Project, Image, Video
from app.services.storage import storage_service
from app.core.config import settings

from app.api.v1.users import get_current_user_optional
from app.models import User
from typing import Optional

router = APIRouter()

@router.get("/{slug}/manifest")
async def get_ar_manifest(
    slug: str, 
    db: AsyncSession = Depends(get_db),
    current_user: Optional[User] = Depends(get_current_user_optional)
):
    result = await db.execute(select(Project).where(Project.slug == slug))
    project = result.scalar_one_or_none()

    if not project:
        raise HTTPException(status_code=404, detail="AR Experience not found")

    if not project.is_public:
        # Allow access if the user is logged in and is the owner
        if not current_user or project.user_id != current_user.id:
            raise HTTPException(status_code=403, detail="This AR experience is private")

    vid_res = await db.execute(select(Video).where(Video.id == project.video_id))
    video = vid_res.scalar_one_or_none()

    if not video:
        raise HTTPException(status_code=500, detail="AR assets not found")

    # Get signed video URL (private buckets)
    video_url = storage_service.generate_signed_read_url(settings.SUPABASE_STORAGE_BUCKET_VIDEOS, video.storage_path)

    # If mind_url is stored as a path (compiled client-side), convert it to signed URL
    mind_url = project.mind_url
    if mind_url and not mind_url.startswith("http"):
        mind_url = storage_service.generate_signed_read_url(settings.SUPABASE_STORAGE_BUCKET_IMAGES, mind_url)

    # If no mind_url at all, fallback to the original trigger image signed URL
    if not mind_url and project.image_id:
        img_res = await db.execute(select(Image).where(Image.id == project.image_id))
        image = img_res.scalar_one_or_none()
        if image:
            mind_url = storage_service.generate_signed_read_url(settings.SUPABASE_STORAGE_BUCKET_IMAGES, image.storage_path)

    return {
        "title": project.title,
        "slug": project.slug,
        "mindUrl": mind_url,
        "videoUrl": video_url,
    }
