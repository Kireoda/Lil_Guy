import json
import os
import paho.mqtt.client as mqtt
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.dependencies import get_current_user
from app.database import get_db
from app.models.entities import User, Creature
from app.schemas import (
    CreatureCreate,
    CreatureUpdate,
    CreatureResponse,
)


router = APIRouter(
    prefix="/creatures",
    tags=["Creatures"],
)

def publish_personality(personality):
    client = mqtt.Client(
        callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
        client_id="lilguy-backend-personality"
    )

    username = os.getenv("LILGUY_MQTT_USERNAME")
    password = os.getenv("LILGUY_MQTT_PASSWORD")
    host = os.getenv("LILGUY_MQTT_HOST", "127.0.0.1")
    port = int(os.getenv("LILGUY_MQTT_PORT", "1883"))

    if not username or not password:
        raise RuntimeError("MQTT backend credentials are missing.")

    client.username_pw_set(username, password)
    client.connect(host, port, keepalive=60)
    client.loop_start()

    try:
        payload = json.dumps({"personality": personality})

        result = client.publish(
            "lilguy/device/config",
            payload,
            qos=1,
            retain=True
        )

        result.wait_for_publish(timeout=5)

        if not result.is_published():
            raise RuntimeError("Personality MQTT message was not published.")

        print(f"Published personality update: {personality}")

    finally:
        client.disconnect()
        client.loop_stop()


@router.post("/", response_model=CreatureResponse, status_code=status.HTTP_201_CREATED)
def create_creature(
    creature_data: CreatureCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    # Check whether the user already has a creature
    existing_creature = db.scalar(
        select(Creature).where(Creature.owner_id == current_user.id)
    )

    if existing_creature:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="You already have a Lil_Guy"
        )

    # Create the creature
    new_creature = Creature(
        name=creature_data.name,
        personality=creature_data.personality,
        owner_id=current_user.id,
    )

    db.add(new_creature)
    db.commit()
    db.refresh(new_creature)

    return new_creature

@router.get("/", response_model=CreatureResponse)
def get_creature(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    creature = db.scalar(
        select(Creature).where(Creature.owner_id == current_user.id)
    )

    if creature is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="You don't have a Lil_Guy yet"
        )

    return creature

@router.put("/", response_model=CreatureResponse)
def update_creature(
    creature_data: CreatureUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    creature = db.scalar(
        select(Creature).where(Creature.owner_id == current_user.id)
    )

    if creature is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="You don't have your lil guy yet"
        )

    personality_changed = (
        creature_data.personality is not None
        and creature_data.personality != creature.personality
    )

    if creature_data.name is not None:
        creature.name = creature_data.name

    if creature_data.personality is not None:
        creature.personality = creature_data.personality

    db.commit()
    db.refresh(creature)

    if personality_changed:
        try:
            publish_personality(creature.personality)
        except Exception as error:
            print(f"Could not publish personality update: {error}")

    return creature