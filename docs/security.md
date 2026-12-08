# Security Documentation

## Security Overview

Security is considered throughout the development of Lil_Guy to protect user accounts, device communication and stored information.

The project uses several security measures across the web application, MQTT communication and AWS deployment. These include password hashing, session-based authentication, HTTPS, MQTT authentication, TLS encryption and broker access controls.

## User Authentication and Access Control

The web application uses session-based authentication to manage user access.

Implemented security measures include:

- **Argon2 password hashing:** User passwords are hashed before being stored in the database. Plain-text passwords are not stored.
- **Session-based authentication:** Sessions are used to maintain authenticated users between requests.
- **Protected routes:** Application routes that require authentication check whether the user has an active session.
- **User access control:** Users must authenticate before accessing protected creature management functionality.

These measures help prevent unauthorised access to user accounts and application functionality.

## MQTT Broker and Device Security

Mosquitto is used as the MQTT broker to provide communication between the Raspberry Pi and the FastAPI backend.

The broker requires username and password authentication. Separate credentials are used for the physical device and backend application.

Access Control Lists (ACLs) restrict which topics each account can access.

The device account has permission to:
- Publish device status updates.
- Publish interaction events.
- Subscribe to personality configuration updates.

The backend account has permission to:
- Subscribe to device status updates.
- Subscribe to interaction events.
- Publish personality configuration updates.

This prevents each client from accessing MQTT topics beyond the permissions required for its role.

## Network Communication and Encryption

Different communication methods are used between the system components.

### Browser to Web Application

The web application is accessible through HTTPS using the custom domain:

**https://lilguy.ie**

Caddy acts as a reverse proxy and manages HTTPS certificates through Let's Encrypt. Incoming browser requests are forwarded to the FastAPI application running locally on the AWS server.

### Raspberry Pi to MQTT Broker

The Raspberry Pi connects to the AWS-hosted Mosquitto broker using MQTT over TLS on port 8883.

TLS encrypts communication between the physical device and the broker, helping protect messages and credentials while they are transmitted.

### Backend to MQTT Broker

The FastAPI backend connects to Mosquitto through the local loopback address, `127.0.0.1`, using port 1883.

This connection is restricted to the AWS server rather than being exposed as a public MQTT listener.

## Database Security and Data Protection

SQLite is used to store application information, including user accounts, creature information and interaction records.

SQLAlchemy is used for database access and interaction with the stored data.

Password security is handled through Argon2 hashing, meaning stored password values are not plain-text passwords.

The database is hosted on the AWS server and is accessed by the application backend.

## AWS and Web Server Security

The application is hosted on an AWS EC2 virtual server running Ubuntu.

Security measures include:

- **Restricted SSH access:** SSH access is restricted through AWS security group rules to an authorised IP address.
- **Firewall rules:** Only required public ports are exposed.
- **HTTPS:** Public web traffic is handled through Caddy using HTTPS.
- **Local backend services:** The FastAPI application and local MQTT listener communicate internally on the server.
- **Service management:** The application runs as a systemd service.

The MQTT broker's local port 1883 is not exposed publicly. The device connects through the TLS-enabled listener on port 8883.

## Secrets and Credential Management

Sensitive configuration is stored using environment variables rather than being hard-coded into the application source code.

This includes:
- Session secret.
- MQTT broker credentials.
- MQTT connection settings.

The `.env` file is excluded from version control so that credentials and other sensitive configuration are not uploaded to the public GitHub repository.

## Security Testing

Security-related functionality was checked during development.

| Area | Security Measure |
|---|---|
| Password storage | Argon2 password hashing implemented. |
| User authentication | Session-based authentication implemented. |
| Protected pages | Authentication checks applied to protected routes. |
| Browser communication | HTTPS configured through Caddy. |
| MQTT authentication | Separate device and backend credentials configured. |
| MQTT permissions | Broker ACL rules configured for topic access. |
| Device communication | MQTT over TLS configured on port 8883. |
| Server access | SSH access restricted through AWS security group rules. |
| Credentials | Sensitive configuration stored in environment variables. |

## Known Security Risks and Limitations

Although several security measures have been implemented, some limitations remain.

- SQLite is used as the database, rather than a dedicated database server.
- The backend's local MQTT connection uses port 1883 without TLS. This listener is restricted to the local AWS server.
- The MQTT TLS certificate is managed separately from the browser-facing HTTPS configuration and may require attention when certificates are renewed.
- Automated database backups have not been implemented.
- Security testing has focused on verifying the implemented authentication, communication and access-control configuration rather than a full penetration test.

These limitations could be addressed through additional security testing, automated backups and improved certificate management.
