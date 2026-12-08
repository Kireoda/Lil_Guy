
from fastapi import APIRouter, Depends, Request
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.entities import Creature, Interaction
from app.schemas import InteractionResponse
from app.auth import get_current_user
from app.models.entities import User


router = APIRouter(
    prefix="/interactions",
    tags=["Interactions"],
)


@router.get("/")
def interactions_page(
    request: Request,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    creature = db.scalar(
        select(Creature).where(Creature.owner_id == current_user.id)
    )

    interactions = []

    if creature:
        interactions = db.scalars(
            select(Interaction)
            .where(Interaction.creature_id == creature.id)
            .order_by(Interaction.occurred_at.desc())
        ).all()

    return templates.TemplateResponse(
        request=request,
        name="interactions.html",
        context={
            "current_user": current_user,
            "creature": creature,
            "interactions": interactions,
        },
    )
