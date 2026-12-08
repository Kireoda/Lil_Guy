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
