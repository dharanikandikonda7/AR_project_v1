from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from pydantic import BaseModel
import uuid

from app.database.session import get_db
from app.models import Project, AnalyticsEvent, User
from app.api.v1.users import get_current_user

router = APIRouter()

class EventBody(BaseModel):
    event_type: str  # scan, play, completion, view

@router.post("/{slug}/event", status_code=status.HTTP_201_CREATED)
async def track_event(
    slug: str,
    body: EventBody,
    request: Request,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(Project).where(Project.slug == slug))
    project = result.scalar_one_or_none()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    event = AnalyticsEvent(
        id=uuid.uuid4(),
        project_id=project.id,
        event_type=body.event_type,
        user_agent=request.headers.get("user-agent", ""),
        ip_address=request.client.host if request.client else None
    )
    db.add(event)

    # Increment counters on project directly
    if body.event_type == "view":
        project.view_count = (project.view_count or 0) + 1
    elif body.event_type == "scan":
        project.scan_count = (project.scan_count or 0) + 1
    elif body.event_type == "play":
        project.play_count = (project.play_count or 0) + 1
    elif body.event_type == "completion":
        project.completion_count = (project.completion_count or 0) + 1

    db.add(project)
    await db.commit()
    return {"success": True}

@router.get("/dashboard")
async def get_dashboard_analytics(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Aggregate analytics for the current user's projects."""
    result = await db.execute(select(Project).where(Project.user_id == current_user.id))
    projects = result.scalars().all()

    total_views = sum(p.view_count or 0 for p in projects)
    total_scans = sum(p.scan_count or 0 for p in projects)
    total_plays = sum(p.play_count or 0 for p in projects)
    total_completions = sum(p.completion_count or 0 for p in projects)

    return {
        "total_projects": len(projects),
        "total_views": total_views,
        "total_scans": total_scans,
        "total_plays": total_plays,
        "total_completions": total_completions,
        "storage_used_bytes": current_user.storage_used_bytes,
    }
