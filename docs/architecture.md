# System Architecture

## Architecture Overview

Lil_Guy has two main parts: the physical creature and the web application hosted on AWS. The Raspberry Pi 5 controls the creature's behaviour and communicates with the backend through an MQTT broker. The backend handles device events, stores information in a database and allows users to interact with Lil_Guy through the website.

Mosquitto is used as the MQTT broker to facilitate communication between the Raspberry Pi and the FastAPI backend.

## Architecture Diagram
[in images folder]

## Data Flow

### Device to Web Application

1. The touch sensor detects whether Lil_Guy is being poked or petted, while the light and PIR sensors detect changes in light conditions and movement.
2. The Raspberry Pi processes these inputs and updates Lil_Guy's mood. For example, a short touch makes him annoyed, a longer touch makes him happy, and darkness makes him sleepy.
3. The Raspberry Pi updates the OLED display to show the new expression and activates the buzzer or LEDs when needed.
4. The device publishes an MQTT message containing details such as the interaction type, current mood and timestamp.
5. The FastAPI backend receives the message through its MQTT subscription and saves the relevant mood and interaction information to the database.
6. The website retrieves the latest stored information to show Lil_Guy's reported mood and recent interactions.

### Web Application to Device

1. The user can use the website settings to rename Lil_Guy or change his personality type. They can also view his current mood and recent interactions through the dashboard.
2. FastAPI checks that the user is logged in and validates any changes they request.
3. The backend saves settings, such as Lil_Guy's name and personality, to the database. When the personality is changed, the backend also publishes the updated personality to the MQTT configuration topic.
4. The Raspberry Pi receives the message through its MQTT subscription, checks that the personality is valid and applies the change to Lil_Guy's behaviour and OLED display.

The personality configuration message is retained by the MQTT broker, allowing the device to receive the latest personality setting when it reconnects.

## Communication and Security

- **Browser to web server:** The website uses HTTPS to encrypt communication between the user's browser and the server. Users must log in to access protected features.

- **Raspberry Pi to MQTT broker:** The Raspberry Pi uses MQTT over TLS to send events and receive configuration updates securely. Authentication and topic permissions control which messages the device is allowed to send and receive.

- **Backend to database:** FastAPI uses SQLAlchemy to store and retrieve user details, creature settings and interaction history. Database access is handled by the backend rather than being directly accessible from the public internet.

- **Backend to MQTT broker:** FastAPI subscribes to messages from the creature and publishes updated settings to the relevant MQTT topics. The backend connects to the broker through its local listener on the AWS server, using separate MQTT credentials.

Credentials, passwords and other sensitive information are kept out of the GitHub repository and stored using environment variables.

## Design Decisions

- **Local processing:** The Raspberry Pi handles Lil_Guy's basic reactions itself, so he can still respond to sensors without needing a cloud connection for every interaction.

- **MQTT publish-subscribe:** MQTT allows the Raspberry Pi and backend to exchange messages without needing to communicate directly with each other.

- **FastAPI backend:** FastAPI handles the website, user authentication, database operations and communication with the creature.

- **Cloud hosting:** The website is hosted on AWS and accessed through a custom domain using HTTPS, as required by the CA.

- **Limited initial scope:** The focus was on getting the sensors, mood system, OLED display, MQTT communication and secure website working. Additional features, such as notifications and scheduled sleep behaviours, were left as potential future improvements.

## MQTT Topics

The application uses the following MQTT topics:

| Topic | Publisher | Subscriber | Purpose |
|---|---|---|---|
| `lilguy/device/status` | Raspberry Pi | FastAPI backend | Sends the creature's current mood. |
| `lilguy/device/events` | Raspberry Pi | FastAPI backend | Sends interaction events and the resulting mood. |
| `lilguy/device/config` | FastAPI backend | Raspberry Pi | Sends personality updates to the physical device. |

The device sends status and interaction information as JSON messages. The backend processes these messages and updates the database.

The configuration topic is used to send personality changes from the website to the physical device. The retained MQTT message ensures that the latest personality setting is available when the device reconnects.

## Outstanding Decisions

The main system architecture and communication methods have been implemented. Potential future improvements include:

- Adding a dedicated device heartbeat to improve online/offline status reporting.
- Improving how the device handles messages when the internet connection is unavailable.
- Expanding the system to support multiple physical creatures.
