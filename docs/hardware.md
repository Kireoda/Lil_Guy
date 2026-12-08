# Hardware Documentation

## Hardware Overview

The physical Lil_Guy prototype is built using a Raspberry Pi 5 (2 GB), which controls the connected sensors and output components. The components allow Lil_Guy to detect movement, touch and changes in light conditions, and respond through its OLED display, LEDs and buzzer.

The components are connected to the Raspberry Pi using its GPIO pins, with a breadboard and jumper wires used to organise the connections. The hardware is housed inside a plastic enclosure.

## Hardware Components

| Component | Purpose |
|---|---|
| Raspberry Pi 5 (2 GB) | Main controller responsible for processing sensor input and controlling outputs. |
| OLED Display (SSD1306) | Displays Lil_Guy's facial expressions based on its current mood and personality. |
| PIR Motion Sensor (HC-SR501) | Detects movement and allows Lil_Guy to wake up when activity is detected. |
| TTP223 Capacitive Touch Sensors (x2) | Detect touch interactions, allowing Lil_Guy to respond differently to short and long touches. |
| Photoresistor Light Sensor | Detects changes in surrounding light conditions, influencing Lil_Guy's mood. |
| Piezo Buzzer | Produces a short sound in response to touch interactions. |
| Blue LED | Provides visual feedback as part of Lil_Guy's behaviour. |
| Yellow LED | Provides additional visual feedback as part of Lil_Guy's behaviour. |
| Breadboard and Jumper Wires | Used to connect the components to the Raspberry Pi GPIO pins. |
| Plastic Enclosure | Houses and protects the physical components. |

## GPIO Pin Connections

The components are connected to the Raspberry Pi using the following physical pins and GPIO assignments.

| Component | Physical Pin | GPIO / Function |
|---|---:|---|
| OLED VCC | 1 | 3.3V |
| OLED SDA | 3 | GPIO2 (SDA) |
| OLED SCL | 5 | GPIO3 (SCL) |
| OLED GND | 25 | GND |
| PIR VCC | 4 | 5V |
| PIR GND | 6 | GND |
| PIR OUT | 11 | GPIO17 |
| Buzzer (+) | 12 | GPIO18 |
| Buzzer (-) | 20 | GND |
| Light Sensor SIG | 13 | GPIO27 |
| Light Sensor GND | 14 | GND |
| Light Sensor VCC | 17 | 3.3V |
| Blue LED SIG | 22 | GPIO25 |
| Blue LED GND | 34 | GND |
| Yellow LED SIG | 16 | GPIO23 |
| Yellow LED GND | 30 | GND |
| Touch Sensor 1 GND | 9 | GND |
| Touch Sensor 1 SIG | 15 | GPIO22 |
| Touch Sensor 2 GND | 39 | GND |
| Touch Sensor 2 SIG | 18 | GPIO24 |

The LEDs are connected using 330 Ω current-limiting resistors.

## Sensor Behaviour

### PIR Motion Sensor

The PIR sensor detects movement in the surrounding area. When motion is detected, an event is sent to the creature logic, changing Lil_Guy's mood to awake. When movement stops, the mood can return to neutral.

### Capacitive Touch Sensors

Two TTP223 touch sensors are used to detect interactions with Lil_Guy.

- A short touch triggers an annoyed reaction and activates the buzzer.
- A longer touch triggers a happy reaction.

The sensors allow the device to distinguish between different types of interaction.

### Light Sensor

The photoresistor module detects changes in the surrounding light conditions.

- Light detection changes Lil_Guy's mood to awake.
- Darkness detection changes Lil_Guy's mood to sleepy.

## Output Components

### OLED Display

The OLED display shows facial expressions based on Lil_Guy's current mood and personality. The display is controlled by the Raspberry Pi using the Python display implementation.

### LEDs

The blue and yellow LEDs provide additional visual feedback. They are controlled through the Raspberry Pi GPIO pins and blink as part of the device's behaviour.

### Buzzer

The buzzer provides audio feedback when a short touch interaction is detected.

## Wiring Diagram

The hardware wiring diagram shows the Raspberry Pi, connected sensors, output components, breadboard and GPIO pin assignments.

**[Insert Raspberry Pi Wiring Diagram Here]**

## Hardware Implementation

The Raspberry Pi runs the Python device application, which reads sensor input and controls the connected output components. The sensor events are passed to the creature logic, which updates Lil_Guy's mood and display.

The device also connects to the cloud application through MQTT, allowing it to send status and interaction updates and receive personality configuration changes.
