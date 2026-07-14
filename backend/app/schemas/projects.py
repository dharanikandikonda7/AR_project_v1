from pydantic import BaseModel
from typing import Optional
import uuid
from datetime import datetime

class ProjectCreate(BaseModel):
    title: str
    description: Optional[str] = None
    image_id: uuid.UUID
    video_id: uuid.UUID
    mind_url: Optional[str] = None
    is_public: Optional[bool] = False
    collection_id: Optional[uuid.UUID] = None

class ProjectUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    is_public: Optional[bool] = None
    collection_id: Optional[uuid.UUID] = None

class ProjectResponse(BaseModel):
    id: uuid.UUID
    user_id: uuid.UUID
    title: str
    description: Optional[str] = None
    slug: str
    image_id: Optional[uuid.UUID] = None
    video_id: Optional[uuid.UUID] = None
    mind_url: Optional[str] = None
    is_public: bool
    status: str
    scan_count: int
    play_count: int
    completion_count: int
    view_count: int
    collection_id: Optional[uuid.UUID] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
