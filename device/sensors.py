
from gpiozero import MotionSensor, Button, LED, Buzzer
from signal import pause

class LilGuySensors:
    def __init__(self, creature):
        self.creature = creature

        # PIR motion sensor
        self.motion_sensor = MotionSensor(17)

        # Touch sensors
        self.touch_sensor_1 = Button(22, pull_up=False, hold_time=1)
        self.touch_sensor_2 = Button(24, pull_up=False, hold_time=1)

        # Light sensor digital output
        self.light_sensor = Button(27, pull_up=False)

        # LEDs
        self.blue_led = LED(25)
        self.yellow_led = LED(23)

        # Buzzer
        self.buzzer = Buzzer(18)

        # Track long touches
        self.long_touch_1 = False
        self.long_touch_2 = False

        # Register motion events
        self.motion_sensor.when_motion = self._motion_detected
        self.motion_sensor.when_no_motion = self._motion_stopped

        # Register touch events
        self.touch_sensor_1.when_pressed = self._touch_1_pressed
        self.touch_sensor_1.when_held = self._touch_1_held
        self.touch_sensor_1.when_released = self._touch_1_released

        self.touch_sensor_2.when_pressed = self._touch_2_pressed
        self.touch_sensor_2.when_held = self._touch_2_held
        self.touch_sensor_2.when_released = self._touch_2_released

        # Register light events
        self.light_sensor.when_pressed = self._dark_detected
        self.light_sensor.when_released = self._light_detected

    # LED and buzzer functions
    def _start_leds(self):
        self.blue_led.blink(on_time=0.5, off_time=1.5, background=True)
        self.yellow_led.blink(on_time=0.5, off_time=1.5, background=True)

    def _beep(self):
        self.buzzer.beep(on_time=0.15, off_time=0.1, n=1, background=True)

    # Motion events
    def _motion_detected(self):
        print("MOVEMENT")
        self.creature.handle_event("motion_detected")

    def _motion_stopped(self):
        print("NO movement")
        self.creature.handle_event("motion_stopped")

    # Touch sensor 1
    def _touch_1_pressed(self):
        self.long_touch_1 = False

    def _touch_1_held(self):
        self.long_touch_1 = True

    def _touch_1_released(self):
        if self.long_touch_1:
            print("LONG TOUCH")
            self.creature.handle_event("long_touch")
        else:
            print("SHORT TOUCH")
            self._beep()
            self.creature.handle_event("short_touch")

    # Touch sensor 2
    def _touch_2_pressed(self):
        self.long_touch_2 = False

    def _touch_2_held(self):
        self.long_touch_2 = True

    def _touch_2_released(self):
        if self.long_touch_2:
            print("LONG TOUCH")
            self.creature.handle_event("long_touch")
        else:
            print("SHORT TOUCH")
            self._beep()
            self.creature.handle_event("short_touch")

    # Light events
    def _light_detected(self):
        print("LIGHT")
        self.creature.handle_event("light_detected")

    def _dark_detected(self):
        print("DARKNESS")
        self.creature.handle_event("darkness_detected")

    def start(self):
        print("Sensors runningggg")
        self._start_leds()
        pause()

    def stop(self):
        self.blue_led.off()
        self.yellow_led.off()
        self.buzzer.off()

        self.blue_led.close()
        self.yellow_led.close()
        self.buzzer.close()

        self.motion_sensor.close()
        self.touch_sensor_1.close()
        self.touch_sensor_2.close()
        self.light_sensor.close()

        print("Hardware stopped")


if __name__ == "__main__":
    from creature import LilGuyCreature

    creature = LilGuyCreature()
    sensors = LilGuySensors(creature)

    try:
        sensors.start()
    except KeyboardInterrupt:
        print("Stopping Lil_Guy...")
    finally:
        sensors.stop()
