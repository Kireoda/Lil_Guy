from display import LilGuyDisplay


class LilGuyCreature:
    def __init__(self, mqtt_client=None):
        self.mood = "neutral"
        self.personality = "Curious"
        self.mqtt_client = mqtt_client

        # Initialise OLED display
        self.display = LilGuyDisplay()

        # Show initial expression
        self.display.show_face(self.mood, self.personality)

    def handle_event(self, event):
        previous_mood = self.mood

        if event == "motion_detected":
            self.mood = "awake"

        elif event == "motion_stopped":
            self.mood = "neutral"

        elif event == "short_touch":
            self.mood = "annoyed"

        elif event == "long_touch":
            self.mood = "happy"

        elif event == "light_detected":
            self.mood = "awake"

        elif event == "darkness_detected":
            self.mood = "sleepy"

        else:
            print(f"Unknown event: {event}")
            return

        if self.mqtt_client:
            self.mqtt_client.publish_interaction(event, self.mood)

        if self.mood != previous_mood:
            print(f"Lil_Guy mood changed: {previous_mood} -> {self.mood}")

            # Update OLED expression
            self.display.show_face(self.mood, self.personality)

            if self.mqtt_client:
                self.mqtt_client.publish_mood(self.mood)

    def set_personality(self, personality):
        self.personality = personality
        self.display.show_face(self.mood, self.personality)

    def get_mood(self):
        return self.mood

    def close(self):
        self.display.close()
