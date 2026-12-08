
# Testing Documentation

## Testing Overview

Testing was carried out throughout development to check the hardware, software, web application and communication between the Raspberry Pi and cloud server.

## Hardware and Sensor Testing

The Raspberry Pi components were tested to check that inputs and outputs worked correctly.

- PIR sensor detects movement.
- Touch sensors detect short and long touches.
- Light sensor detects light and darkness.
- OLED updates facial expressions.
- LEDs blink and buzzer responds to touch.

## Creature Behaviour Testing

Sensor events were tested to check that Lil_Guy's mood changed correctly.

| Event | Expected Mood / Response |
|---|---|
| Motion detected | Awake |
| Motion stopped | Neutral |
| Short touch | Annoyed + buzzer |
| Long touch | Happy |
| Light detected | Awake |
| Darkness detected | Sleepy |

## Web Application Testing

The following functionality was tested:

- User registration, login and logout.
- Creature creation and management.
- Updating creature name and personality.
- Viewing mood and interaction information.
- Accessing protected pages.

## MQTT Communication Testing

MQTT communication between the Raspberry Pi and AWS backend was tested.

- Raspberry Pi connects to the MQTT broker.
- Device publishes status and interaction events.
- Backend receives device messages.
- Website personality changes are sent to the Raspberry Pi.
- Physical OLED updates when personality changes.

## Database Testing

Checked that user accounts, creature information and interaction records could be stored and retrieved using SQLite and SQLAlchemy.

## Security Testing

Checked the main security measures:

- Argon2 password hashing.
- Session-based authentication and protected routes.
- HTTPS for the website.
- MQTT authentication and TLS.
- MQTT topic permissions using ACLs.
- Restricted SSH access to AWS.

## AWS Deployment and HTTPS Testing

Confirmed that the application is accessible through `https://lilguy.ie`, with Caddy handling HTTPS and forwarding requests to FastAPI.

## Test Results and Evidence

Testing evidence includes hardware photographs, application screenshots, Raspberry Pi terminal output, MQTT logs and the website-to-device personality update demonstration.

## Known Issues and Future Improvements

- Improve sensor testing in different environments.
- Test behaviour during network interruptions.
- Improve MQTT reconnection handling.
- Add automated tests and database backups.
