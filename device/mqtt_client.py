import json
import os
import time
import paho.mqtt.client as mqtt

class LilGuyMQTT:
    def __init__(self):
        #Read broker settings from environment variables
        self.broker = os.getenv("LILGUY_MQTT_HOST")
        self.port = int(os.getenv("LILGUY_MQTT_PORT", "8883"))
        self.username = os.getenv("LILGUY_MQTT_USERNAME")
        self.password = os.getenv("LILGUY_MQTT_PASSWORD")
        self.creature = None

        if not self.broker:
            raise ValueError("LILGUY_MQTT_HOST is not configured")

        # Create MQTT client
        self.client = mqtt.Client(
            mqtt.CallbackAPIVersion.VERSION2,
            client_id="lilguy-device"
        )

        # Configure authentication
        if self.username and self.password:
            self.client.username_pw_set(self.username, self.password)

        # Enable TLS encryption
        self.client.tls_set()

        # Register MQTT callbacks
        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message

    def set_creature(self, creature):
        self.creature = creature

    def on_connect(self, client, userdata, flags, reason_code, properties):
        if reason_code == 0:
            print("Connected to MQTT broker!")
            client.subscribe("lilguy/device/config", qos=1)
            print("Subscribed to personality updates!")
        else:
            print(f"MQTT connection failed: {reason_code}")

    def on_message(self, client, userdata, message):
        try:
            payload = json.loads(message.payload.decode("utf-8"))

            if message.topic == "lilguy/device/config":
                personality = payload.get("personality")

                if personality in ["Curious", "Grumpy", "Affectionate"]:
                    if self.creature:
                        self.creature.set_personality(personality)
                        print(f"Personality updated: {personality}")
                    else:
                        print("Personality received, but creature is not ready.")
                else:
                    print("Invalid personality received.")

        except (json.JSONDecodeError, UnicodeDecodeError) as error:
            print(f"Invalid MQTT message: {error}")

    def connect(self):
        print("Connecting to MQTT broker...")

        self.client.connect(self.broker, self.port, 60)
        self.client.loop_start()

        print("Connected to MQTT broker!")

    def publish_mood(self, mood):
        message = {
            "mood": mood,
            "timestamp": int(time.time())
        }

        self.client.publish(
            "lilguy/device/status",
            json.dumps(message),
            qos=1
        )

        print(f"Published mood: {mood}")

    def publish_interaction(self, event, mood):
        message = {
            "event": event,
            "mood": mood,
            "timestamp": int(time.time())
        }

        self.client.publish(
            "lilguy/device/events",
            json.dumps(message),
            qos=1
        )

        print(f"Published interaction: {event}")

    def disconnect(self):
        self.client.loop_stop()
        self.client.disconnect()
        print("Disconnected from MQTT broker")
