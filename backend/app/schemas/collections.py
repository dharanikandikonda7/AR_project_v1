from pydantic import BaseModel
from typing import Optional
import uuid
from datetime import datetime

class CollectionCreate(BaseModel):
    name: str
    description: Optional[str] = None
    is_public: Optional[bool] = False

class CollectionUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    is_public: Optional[bool] = None

class CollectionResponse(BaseModel):
    id: uuid.UUID
    user_id: uuid.UUID
    name: str
    description: Optional[str] = None
    is_public: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
