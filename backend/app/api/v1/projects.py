from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List
import uuid

from app.database.session import get_db
from app.models import Project, Image, Video, User
from app.schemas.projects import ProjectCreate, ProjectUpdate, ProjectResponse
from app.api.v1.users import get_current_user

router = APIRouter()

@router.post("/", response_model=ProjectResponse, status_code=status.HTTP_201_CREATED)
async def create_project(
    project_in: ProjectCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    img_res = await db.execute(select(Image).where(Image.id == project_in.image_id, Image.user_id == current_user.id))
    image = img_res.scalar_one_or_none()
    if not image:
        raise HTTPException(status_code=404, detail="Image not found or does not belong to you.")

    vid_res = await db.execute(select(Video).where(Video.id == project_in.video_id, Video.user_id == current_user.id))
    video = vid_res.scalar_one_or_none()
    if not video:
        raise HTTPException(status_code=404, detail="Video not found or does not belong to you.")

    slug = str(uuid.uuid4())[:8]

    project = Project(
        id=uuid.uuid4(),
        user_id=current_user.id,
        title=project_in.title,
        description=project_in.description,
        slug=slug,
        image_id=image.id,
        video_id=video.id,
        mind_url=project_in.mind_url,
        is_public=project_in.is_public or False,
        collection_id=project_in.collection_id,
        status="ready"
    )
    db.add(project)
    await db.commit()
    await db.refresh(project)
    return project

@router.get("/", response_model=List[ProjectResponse])
async def get_projects(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(Project).where(Project.user_id == current_user.id))
    return result.scalars().all()

@router.get("/{id}", response_model=ProjectResponse)
async def get_project(
    id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(Project).where(Project.id == id, Project.user_id == current_user.id))
    project = result.scalar_one_or_none()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project

@router.patch("/{id}", response_model=ProjectResponse)
async def update_project(
    id: uuid.UUID,
    project_in: ProjectUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(Project).where(Project.id == id, Project.user_id == current_user.id))
    project = result.scalar_one_or_none()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    if project_in.title is not None:
        project.title = project_in.title
    if project_in.description is not None:
        project.description = project_in.description
    if project_in.is_public is not None:
        project.is_public = project_in.is_public
    if project_in.collection_id is not None:
        project.collection_id = project_in.collection_id
    db.add(project)
    await db.commit()
    await db.refresh(project)
    return project

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_project(
    id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(Project).where(Project.id == id, Project.user_id == current_user.id))
    project = result.scalar_one_or_none()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    await db.delete(project)
    await db.commit()
