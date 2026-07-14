from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel
import uuid
import mimetypes

from app.database.session import get_db
from app.models import Image, Video, User
from app.api.v1.users import get_current_user
from app.services.storage import storage_service
from app.core.config import settings

router = APIRouter()


class UploadInitRequest(BaseModel):
    filename: str
    content_type: str
    file_size_bytes: int


class UploadInitResponse(BaseModel):
    upload_url: str
    file_id: str
    path: str


@router.post("/image/init", response_model=UploadInitResponse)
async def init_image_upload(
    req: UploadInitRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    # Allow image/* and application/octet-stream (for .mind files)
    if not (req.content_type.startswith("image/") or req.content_type == "application/octet-stream"):
        raise HTTPException(status_code=400, detail="Invalid content type for image upload.")

    ext = mimetypes.guess_extension(req.content_type) or ".bin"
    if req.filename.endswith(".mind"):
        ext = ".mind"

    file_id = uuid.uuid4()
    path = f"{current_user.id}/{file_id}{ext}"

    try:
        signed_url = storage_service.generate_signed_upload_url(
            settings.SUPABASE_STORAGE_BUCKET_IMAGES, path
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Storage error: {str(e)}")

    # Only create a DB image record for actual image uploads (not .mind blobs)
    if req.content_type.startswith("image/"):
        new_image = Image(
            id=file_id,
            user_id=current_user.id,
            storage_path=path,
            file_size_bytes=req.file_size_bytes,
            mime_type=req.content_type,
            processing_status="ready"
        )
        db.add(new_image)
        current_user.storage_used_bytes = (current_user.storage_used_bytes or 0) + req.file_size_bytes
        db.add(current_user)
        await db.commit()

    return {"upload_url": signed_url, "file_id": str(file_id), "path": path}


@router.post("/video/init", response_model=UploadInitResponse)
async def init_video_upload(
    req: UploadInitRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    if not req.content_type.startswith("video/"):
        raise HTTPException(status_code=400, detail="Invalid content type for video upload.")

    ext = mimetypes.guess_extension(req.content_type) or ".bin"
    file_id = uuid.uuid4()
    path = f"{current_user.id}/{file_id}{ext}"

    try:
        signed_url = storage_service.generate_signed_upload_url(
            settings.SUPABASE_STORAGE_BUCKET_VIDEOS, path
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Storage error: {str(e)}")

    new_video = Video(
        id=file_id,
        user_id=current_user.id,
        storage_path=path,
        file_size_bytes=req.file_size_bytes,
        mime_type=req.content_type
    )
    db.add(new_video)
    current_user.storage_used_bytes = (current_user.storage_used_bytes or 0) + req.file_size_bytes
    db.add(current_user)
    await db.commit()

    return {"upload_url": signed_url, "file_id": str(file_id), "path": path}
