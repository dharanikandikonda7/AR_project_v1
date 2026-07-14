from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List
import uuid

from app.database.session import get_db
from app.models import Collection, User
from app.schemas.collections import CollectionCreate, CollectionUpdate, CollectionResponse
from app.api.v1.users import get_current_user

router = APIRouter()

@router.post("/", response_model=CollectionResponse, status_code=status.HTTP_201_CREATED)
async def create_collection(
    col_in: CollectionCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    col = Collection(
        id=uuid.uuid4(),
        user_id=current_user.id,
        name=col_in.name,
        description=col_in.description,
        is_public=col_in.is_public or False
    )
    db.add(col)
    await db.commit()
    await db.refresh(col)
    return col

@router.get("/", response_model=List[CollectionResponse])
async def get_collections(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(Collection).where(Collection.user_id == current_user.id))
    return result.scalars().all()

@router.get("/{id}", response_model=CollectionResponse)
async def get_collection(
    id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(Collection).where(Collection.id == id, Collection.user_id == current_user.id))
    col = result.scalar_one_or_none()
    if not col:
        raise HTTPException(status_code=404, detail="Collection not found")
    return col

@router.patch("/{id}", response_model=CollectionResponse)
async def update_collection(
    id: uuid.UUID,
    col_in: CollectionUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(Collection).where(Collection.id == id, Collection.user_id == current_user.id))
    col = result.scalar_one_or_none()
    if not col:
        raise HTTPException(status_code=404, detail="Collection not found")
    if col_in.name is not None:
        col.name = col_in.name
    if col_in.description is not None:
        col.description = col_in.description
    if col_in.is_public is not None:
        col.is_public = col_in.is_public
    db.add(col)
    await db.commit()
    await db.refresh(col)
    return col

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_collection(
    id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(Collection).where(Collection.id == id, Collection.user_id == current_user.id))
    col = result.scalar_one_or_none()
    if not col:
        raise HTTPException(status_code=404, detail="Collection not found")
    await db.delete(col)
    await db.commit()
