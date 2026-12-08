# Lil_Guy

## Project Overview
Lil_Guy is an interactive digital companion inspired by virtual pet applications such as Pou. The project combines a physical creature with a cloud-hosted web application, allowing users to interact with their companion in the real world and monitor its mood online.

The physical creature is housed in a small enclosure and uses a Raspberry Pi 5 to control its sensors and outputs. An OLED display shows facial expressions, while touch, light and motion sensors influence its behaviour. A buzzer and LEDs provide additional feedback.

The cloud-hosted web application allows users to register, create and manage their creature, and view information about its status and interactions.

The project is being developed as an IoT Continuous Assessment for Software Development.

## Project Objectives
- Develop an interactive physical companion using a Raspberry Pi 5 and electronic components.
- Implement a simple personality and mood system that responds to sensor input and user interactions.
- Establish secure communication between the physical device and a cloud-hosted web application using MQTT.
- Develop a web application that allows users to manage their creature and view its current mood and interaction history.
- Store relevant device, creature and user information in a database.
- Deploy the web application on AWS using a custom domain and HTTPS.
- Apply appropriate security measures to protect user accounts, device communication and stored data.

## Features
### Physical Creature
- Display facial expressions and moods using an OLED screen.
- React differently to short touches and longer interactions.
- Become sleepy depending on light conditions.
- Wake up when motion or light is detected.
- Use buzzer sounds and LEDs to communicate with the user.
- Display different facial expressions depending on the selected personality.

### Web Application
- User registration, login and logout.
- Create and manage a personal creature.
- Display creature information and current mood.
- Show interaction history.
- Allow users to customise their creature's name and personality.
- Update the physical device's personality through MQTT when changed on the website.

### Planned Extensions
Additional features may include scheduled sleep and wake behaviours, morning wake-up animations, evening yawns and browser notifications.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Device behaviour, sensor handling and backend development. |
| FastAPI | Web application backend and API. |
| SQLAlchemy | Database access and object-relational mapping. |
| SQLite | Relational database. |
| HTML, CSS and JavaScript | Web interface and client-side interactions. |
| Jinja2 | Server-side HTML templating. |
| Bootstrap | Responsive interface and reusable components. |
| GPIO Zero | Raspberry Pi GPIO and sensor control. |
| Paho MQTT | MQTT client communication. |
| Mosquitto | MQTT broker for publish-subscribe communication. |
| AWS EC2 | Cloud hosting for the web application. |
| Ubuntu | Operating system running on the AWS server. |
| Uvicorn | ASGI server for running FastAPI. |
| Caddy | Reverse proxy and HTTPS management for the deployed website. |
| Let's Encrypt | HTTPS certificate provider. |
| Git and GitHub | Version control and source code management. |

## Hardware Components
The physical prototype includes:

- Raspberry Pi 5 (2 GB) and starter kit.
- OLED display for facial expressions.
- Two TTP223 capacitive touch sensors.
- Light sensor.
- PIR motion sensor.
- Piezo buzzer.
- Blue and yellow LEDs with suitable resistors.
- Breadboard and jumper wires.
- Plastic enclosure for the creature.

## Web Application
The web application is built using FastAPI, Jinja2, HTML, CSS, JavaScript and Bootstrap.
It provides the user-facing interface and handles communication with the database.

### Current Functionality
- User registration and login.
- Password hashing and session-based authentication.
- Protected application routes.
- Creature creation and management.
- Retrieval and updating of creature information.
- Database integration using SQLite and SQLAlchemy.
- Dashboard for accessing creature information and device status.
- Interaction history displaying recorded creature events.
- Settings page for changing the creature's name and personality.
- MQTT integration for sending personality updates to the Raspberry Pi.

### Application Architecture
The frontend communicates with the FastAPI backend through HTTP requests. The backend processes requests, applies application logic and interacts with the SQLite database using SQLAlchemy.

Jinja2 is used to render dynamic information within the HTML templates, while JavaScript handles selected frontend interactions.

The backend also uses an MQTT subscriber to receive messages from the Raspberry Pi and update the database with the creature's mood and interactions.

## Cloud Deployment
The web application is deployed on an AWS EC2 virtual server running Ubuntu.
A custom domain, **https://lilguy.ie**, has been configured to provide public access to the application.

### Deployment Components

- **AWS EC2:** Hosts the application on a cloud-based virtual server.
- **Ubuntu:** Operating system running on the server.
- **Uvicorn:** Runs the FastAPI application.
- **systemd:** Manages the application as a background service.
- **Caddy:** Acts as a reverse proxy and manages HTTPS.
- **DNS:** Directs the custom domain to the AWS server.
- **Let's Encrypt:** Provides HTTPS certificates.

Caddy receives incoming web requests and forwards them to the FastAPI application running locally on the server.
The application is accessible at:

https://lilguy.ie

## System Architecture

The system consists of two main components: the physical creature and the cloud application. An MQTT broker facilitates communication between them.

### Physical Device
The Raspberry Pi manages the creature's local behaviour, including:
- Reading sensor inputs.
- Processing user interactions.
- Managing the creature's mood and personality.
- Controlling the OLED display, LEDs and buzzer.
- Publishing mood and interaction information through MQTT.
- Receiving personality updates from the web application.

The device handles its basic sensor reactions locally, allowing it to respond to physical interactions without requiring a request to the cloud for every event.

### Cloud Application

The AWS-hosted application manages:
- User accounts and authentication.
- Creature information.
- Interaction records.
- Database operations.
- The web dashboard.
- MQTT communication with the physical device.

### Communication

Mosquitto provides MQTT publish-subscribe communication between the Raspberry Pi and the cloud application.

The Raspberry Pi publishes sensor events and creature information to the MQTT broker. The FastAPI backend subscribes to these messages, processes them and stores the relevant information in the database.

The web application can also send information back to the physical device. When a user changes the creature's personality through the settings page, the backend publishes the updated personality through MQTT. The Raspberry Pi receives this message and updates the OLED display.

## Security

Security is considered throughout development to protect user accounts, device communication and stored information.

Implemented security measures include:

- Argon2 password hashing to protect user passwords.
- Session-based authentication.
- Protected routes to prevent unauthorised access.
- Environment variables for sensitive configuration.
- HTTPS/TLS for encrypted browser-to-server communication.
- MQTT username and password authentication.
- MQTT over TLS for communication between the Raspberry Pi and AWS broker.
- Mosquitto ACL permissions to restrict access to MQTT topics.
- Restricted SSH access to the cloud server.
- A local MQTT connection between the backend and broker.

## Version Control

Git and GitHub are used to manage the source code and track development progress.

The project uses a repository with separate application and device components.

Repository: https://github.com/Kireoda/Lil_Guy

Feature branches are used to develop and manage individual parts of the project before merging changes into the main branch.

## Project Status

**Current stage: Working physical prototype integrated with the cloud-hosted web application.**

| Component | Status |
|---|---|
| Raspberry Pi 5 setup | Completed |
| Physical enclosure | Assembled |
| Touch sensor detection | Implemented |
| Short and long touch detection | Implemented |
| LED control | Implemented |
| Buzzer feedback | Implemented |
| PIR motion detection | Implemented |
| Light sensor | Implemented |
| OLED display | Implemented |
| Creature mood logic | Implemented |
| Personality-specific expressions | Implemented |
| Website personality updates to device | Implemented |
| Web application | Implemented |
| User authentication | Implemented |
| Database integration | Implemented |
| Interaction history | Implemented |
| AWS deployment | Completed |
| Custom domain and HTTPS | Configured |
| MQTT communication | Implemented |
| Device-to-cloud integration | Implemented |
| Cloud-to-device integration | Implemented |

## Documentation
Detailed documentation is maintained in the `docs/` directory, including:

- System architecture.
- Hardware wiring diagrams.
- Hardware testing.
- Security decisions.
- Development progress and testing results.

Additional project documentation includes the AI chat log and AI usage declaration.