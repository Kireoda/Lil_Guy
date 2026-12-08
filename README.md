# Lil_Guy

## Project Overview
Lil_Guy is an interactive digital companion inspired by virtual pet applications such as Pou. The project combines a physical creature with a cloud-hosted web application, allowing users to interact with their companion in the real world and monitor its mood online.
The physical creature is housed in a small enclosure and uses a Raspberry Pi 5 to control its sensors and outputs. An OLED display will show facial expressions, while touch, light and motion sensors influence its behaviour. A buzzer and LEDs provide additional feedback.
The cloud-hosted web application allows users to register, create and manage their creature, and view information about its status and interactions. SOME FEATURES ARE NOT YET IMPLEMENTED.

The project is being developed as an IoT Continuous Assessment for Software Development.

## Project Objectives
- Develop an interactive physical companion using a Raspberry Pi 5 and electronic components.
- Implement a simple personality and mood system that responds to sensor input and user interactions.
- Establish secure communication between the physical device and a cloud-hosted web application using MQTT.
- Develop a web application that allows users to manage their creature and view its current mood and interaction history.
- Store relevant device, creature and user information in a database.
- Deploy the web application on AWS using a custom domain and HTTPS.
- Apply appropriate security measures to protect user accounts, device communication and stored data.

## Planned Features
### Physical Creature
- Display facial expressions and moods using an OLED screen.
- React differently to short touches and longer interactions.
- Become sleepy depending on light conditions.
- Wake up when motion is detected.
- Use buzzer sounds and LEDs to communicate its mood.
- Display the current time, subject to final implementation.

### Web Application
- User registration, login and logout.
- Create and manage a personal creature.
- Display creature information and current mood.
- Show interaction history.
- Allow limited customisation, such as changing the creature's name or selecting predefined options.
- Provide a foundation for sleep and wake reminders, depending on development time.

### Planned Extensions
Additional features may include scheduled sleep and wake behaviours, morning wake-up animations, evening yawns and browser notifications. These will be considered after the main hardware, application and communication requirements are working.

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
| MQTT | Planned publish-subscribe communication between the device and cloud application. |
| AWS EC2 | Cloud hosting for the web application. |
| Ubuntu | Operating system running on the AWS server. |
| Uvicorn | ASGI server for running FastAPI. |
| Caddy | Reverse proxy and HTTPS management for the deployed website. |
| Let's Encrypt | HTTPS certificate provider. |
| Git and GitHub | Version control and source code management. |

Technology choices may change during development.

## Hardware Components
The physical prototype includes:

- Raspberry Pi 5 (2 GB) and starter kit.
- OLED display for facial expressions.
- TTP223 capacitive touch sensors.
- Photo-transistor light sensor.
- PIR motion sensor.
- DHT22 temperature and humidity sensor.
- Piezo buzzer.
- LEDs and suitable resistors.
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
- Dashboard for accessing creature information.

### Application Architecture
The frontend communicates with the FastAPI backend through HTTP requests. The backend processes requests, applies application logic and interacts with the SQLite database using SQLAlchemy.

Jinja2 is used to render dynamic information within the HTML templates, while JavaScript handles selected frontend interactions.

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
- **Let's Encrypt:** Provides automatically managed HTTPS certificates.

Caddy receives incoming web requests and forwards them to the FastAPI application running locally on the server.
The application is accessible at:

https://lilguy.ie

## System Architecture

The system consists of two main components: the physical creature and the cloud application.

### Physical Device
The Raspberry Pi manages the creature's local behaviour, including:
- Reading sensor inputs.
- Processing user interactions.
- Managing the creature's mood.
- Controlling the OLED display, LEDs and buzzer.

The device is designed to maintain its basic behaviour locally, even when an internet connection is unavailable.

### Cloud Application

The AWS-hosted application manages:
- User accounts and authentication.
- Creature information.
- Interaction records.
- Database operations.
- The web dashboard.

### Communication
MQTT will provide communication between the Raspberry Pi and the cloud application.
The Raspberry Pi will publish sensor events and creature information to an MQTT broker. The FastAPI backend will subscribe to relevant messages, process them and store the information in the database.
The web application will also provide a foundation for sending supported commands back to the physical device.

**Current status:** The web application is deployed and the Raspberry Pi sensor implementation is underway. Full MQTT communication between the device and cloud application remains to be implemented.

## Security

Security is considered throughout development to protect user accounts, device communication and stored information.
Current security measures include:

- Argon2 password hashing to protect user passwords.
- Session-based authentication.
- Protected routes to prevent unauthorised access.
- Environment variables for sensitive configuration.
- HTTPS/TLS for encrypted browser-to-server communication.
- Encrypted AWS storage volumes.
- Restricted SSH access to the cloud server.

Further security measures planned include:

- MQTT authentication.
- MQTT over TLS.
- Broker permissions and access controls.
- Restricted access to device communication channels and stored data.

## Version Control

Git and GitHub are used to manage the source code and track development progress.
The project uses a shared repository with separate application and device components.
Repository: https://github.com/Kireoda/Lil_Guy
Feature branches are used to develop and test individual parts of the project before merging changes into the main branch.

## Project Status

**Current stage: Web application deployed; physical device development and integration in progress.**

| Component | Status |
|---|---|
| Raspberry Pi setup | Completed |
| Physical enclosure | Assembled |
| Touch sensor detection | Implemented and tested |
| Short and long touch detection | Implemented |
| LED and buzzer testing | Completed |
| PIR motion detection | Connected; further testing required |
| Light sensor | Connected; readings require debugging |
| OLED display | Integration outstanding |
| DHT22 | Integration outstanding |
| Creature mood logic | Initial implementation |
| Web application | Implemented |
| User authentication | Implemented |
| Database integration | Implemented |
| AWS deployment | Completed |
| Custom domain and HTTPS | Configured |
| MQTT communication | Not yet integrated |
| Device-to-cloud integration | Outstanding |

## Documentation
Detailed documentation will be maintained in the `docs/` directory, including:

- System architecture.
- Hardware wiring diagrams.
- Hardware testing.
- Software design and implementation.
- Security decisions.
- Development progress and testing results.

Additional project documentation includes or will be included in the AI chat log and README updates.