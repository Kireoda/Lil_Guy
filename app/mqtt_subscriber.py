
import json
import os
from datetime import UTC, datetime

import paho.mqtt.client as mqtt
from sqlalchemy import select

from app.database import SessionLocal
from app.models.entities import Creature, Interaction

last_message_at = None

def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print("Lil_Guy MQTT subscriber connected!")
        client.subscribe("lilguy/device/status", qos=1)
        client.subscribe("lilguy/device/events", qos=1)
    else:
        print(f"MQTT connection failed: {reason_code}")


def on_message(client, userdata, message):
    global last_message_at
    try:
        payload = json.loads(message.payload.decode("utf-8"))
        last_message_at = datetime.now(UTC)
        print(f"MQTT message received: {message.topic}")

        with SessionLocal() as db:
            creature = db.scalar(select(Creature).order_by(Creature.id))

            if creature is None:
                print("No creature exists yet. Message ignored.")
                return

            if message.topic == "lilguy/device/status":
                mood = payload.get("mood")

                if mood:
                    creature.current_mood = mood
                    creature.is_sleeping = mood == "sleepy"
                    db.commit()
                    print(f"Cute update: creature mood is now {mood}")

            elif message.topic == "lilguy/device/events":
                event = payload.get("event")
                mood = payload.get("mood")

                if event and mood:
                    creature.current_mood = mood
                    creature.is_sleeping = mood == "sleepy"

                    interaction = Interaction(
                        event_type=event,
                        mood=mood,
                        occurred_at=datetime.now(UTC),
                        creature_id=creature.id,
                    )

                    db.add(interaction)
                    db.commit()
                    print(f"Interaction saved: {event} -> {mood}")

    except (json.JSONDecodeError, UnicodeDecodeError) as error:
        print(f"Invalid MQTT message: {error}")
    except Exception as error:
        print(f"Error processing MQTT message: {error}")


def start_mqtt_subscriber():
    client = mqtt.Client(
        callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
        client_id="lilguy-backend",
    )

    username = os.getenv("LILGUY_MQTT_USERNAME")
    password = os.getenv("LILGUY_MQTT_PASSWORD")
    host = os.getenv("LILGUY_MQTT_HOST", "127.0.0.1")
    port = int(os.getenv("LILGUY_MQTT_PORT", "1883"))

    if not username or not password:
        raise RuntimeError("MQTT backend credentials are missing.")

    client.username_pw_set(username, password)
    client.on_connect = on_connect
    client.on_message = on_message

    client.connect(host, port, keepalive=60)
    client.loop_start()

    return client
