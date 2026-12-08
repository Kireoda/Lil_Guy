from app.mqtt_subscriber import start_mqtt_subscriber
from fastapi import FastAPI, Request, Depends
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy import inspect, text, select
from sqlalchemy.orm import Session
import app.mqtt_subscriber as mqtt_subscriber
from datetime import UTC, datetime, timedelta

from app.database import Base, engine, get_db
from app.models.entities import Creature, Interaction, User
from app.routes import users, creatures, interactions
import os
from starlette.middleware.sessions import SessionMiddleware
from dotenv import load_dotenv
from app.dependencies import get_current_user

load_dotenv()

app = FastAPI(title="Lil_Guy")

mqtt_client = None

@app.on_event("startup")
def start_mqtt():
    global mqtt_client
    mqtt_client = start_mqtt_subscriber()

@app.on_event("shutdown")
def stop_mqtt():
    global mqtt_client
    if mqtt_client:
        mqtt_client.loop_stop()
        mqtt_client.disconnect()
        print("Lil_Guy MQTT subscriber disconnected.")

session_secret = os.getenv("SESSION_SECRET")

if not session_secret:
    raise RuntimeError("SESSION_SECRET is missing from environment variables.")

app.add_middleware(
    SessionMiddleware,
    secret_key=session_secret,
    session_cookie="lil_guy_session",
    max_age=60 * 60 * 24,
    same_site="lax",
    https_only=os.getenv("ENVIRONMENT") == "production",
)

# Create DT tables
Base.metadata.create_all(bind=engine)

app.mount(
    "/static",
    StaticFiles(directory="app/static"),
    name="static",
)

templates = Jinja2Templates(directory="app/templates")

app.include_router(users.router)
app.include_router(creatures.router)
app.include_router(interactions.router)


# Landing page
@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={},
    )


@app.get("/dashboard")
def dashboard(
    request: Request,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    creature = db.scalar(
        select(Creature).where(Creature.owner_id == current_user.id)
    )

    recent_interactions = []

    last_seen = mqtt_subscriber.last_message_at

    device_online = (
        last_seen is not None
        and datetime.now(UTC) - last_seen < timedelta(seconds=60)
    )

    if last_seen:
        last_seen_display = last_seen.strftime("%d %b %Y, %H:%M:%S UTC")
    else:
        last_seen_display = "Never connected"

    if creature:
        recent_interactions = db.scalars(
            select(Interaction)
            .where(Interaction.creature_id == creature.id)
            .order_by(Interaction.occurred_at.desc())
            .limit(4)
        ).all()

    return templates.TemplateResponse(
        request=request,
        name="dashboard.html",
        context={
            "current_user": current_user,
            "creature": creature,
            "recent_interactions": recent_interactions,
            "device_online": device_online,
            "last_seen_display": last_seen_display,
        },
    )

# Interaction history page
@app.get("/interactions")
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

# Settings page
@app.get("/settings")
def settings_page(
    request: Request,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    creature = db.scalar(
        select(Creature).where(Creature.owner_id == current_user.id)
    )

    return templates.TemplateResponse(
        request=request,
        name="settings.html",
        context={
            "current_user": current_user,
            "creature": creature,
        },
    )

# Database health check
@app.get("/health/database")
def check_database():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    tables = inspect(engine).get_table_names()

    return {
        "status": "healthy",
        "database": "connected",
        "tables": tables,
    }

# Login page
@app.get("/login")
def login_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="login.html",
        context={},
    )


# Registration page
@app.get("/register")
def register_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="register.html",
        context={},
    )