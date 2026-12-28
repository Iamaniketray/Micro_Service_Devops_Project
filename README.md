# Aniket Kumar Portfolio
### AWS EC2 Deployment Architecture

The application is deployed across two separate EC2 instances inside a custom AWS VPC.

**Frontend EC2**
- Runs the Nginx-based frontend.
- Listens on port 80.
- Proxies API requests to the backend using its private IP.

Start the frontend:

```bash
docker compose -f docker-compose.frontend.yml up -d --build
```

**Backend EC2**
- Runs PostgreSQL and four FastAPI microservices.
- Uses a Docker named volume for PostgreSQL persistence.
- Exposes the APIs on ports 8001–8004.

Start the backend:

```bash
docker compose -f docker-compose.backend.yml up -d --build
```

**Network communication**

| Component | Port |
|---|---:|
| Frontend / Nginx | 80 |
| Profile API | 8001 |
| Projects API | 8002 |
| Contact API | 8003 |
| Health API | 8004 |
| PostgreSQL | 5432 (internal Docker network) |

Backend API access is restricted through the AWS Security Group to traffic originating from the frontend security group.


A responsive portfolio website backed by four small FastAPI services and a shared PostgreSQL database. The site keeps its saved profile and project content visible if the corresponding APIs are unavailable. Contact submissions are saved to PostgreSQL before the existing email-compose flow opens.

## Project structure

```text
portfolio-website/
|-- backend/
|   |-- services/
|   |   |-- contact/main.py
|   |   |-- health/main.py
|   |   |-- profile/main.py
|   |   `-- projects/main.py
|   |-- common.py
|   |-- database.py
|   `-- requirements.txt
|-- tests/
|   |-- test_api.py
|   |-- test_frontend_config.py
|   `-- frontend.test.js
|-- .env.example
|-- app.js
|-- configure_frontend.py
|-- index.html
|-- style.css
`-- aniketphoto.png
```

## Requirements

- Python 3.10 or newer
- PostgreSQL
- Node.js 18 or newer to run the frontend tests
- A modern browser

## Local setup

Run these commands from the `portfolio-website` directory in PowerShell.

### 1. Create a virtual environment and install dependencies

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
```

### 2. Configure PostgreSQL

Create a PostgreSQL database named `portfolio_db`:

```powershell
psql -U postgres -c "CREATE DATABASE portfolio_db;"
```

Then copy the example environment file:

```powershell
Copy-Item .env.example .env
```

Edit `.env` and set `DATABASE_URL` to your PostgreSQL connection string. For example:

```text
DATABASE_URL=postgresql://your_user:your_password@localhost:5432/portfolio_db
```

Set `PROFILE_API_URL`, `PROJECTS_API_URL`, and `CONTACT_API_URL` in the same file to the URLs where each API service will run. The example file contains the local development URLs. Generate the frontend's runtime configuration after editing `.env`:

```powershell
.\.venv\Scripts\python.exe configure_frontend.py
```

This creates `api-config.js`, which is ignored by Git. Run the generator again whenever the API URLs change.

The backend loads `.env` automatically. Environment variables already set by the shell take precedence. Keep `.env` private; it is excluded by `.gitignore`.

The services create their tables and insert starter profile and project rows when they start. Existing rows are not overwritten.

### 3. Start the services

Open four PowerShell terminals in the project directory and run one command in each:

```powershell
.\.venv\Scripts\python.exe -m uvicorn backend.services.profile.main:app --reload --port 8001
```

```powershell
.\.venv\Scripts\python.exe -m uvicorn backend.services.projects.main:app --reload --port 8002
```

```powershell
.\.venv\Scripts\python.exe -m uvicorn backend.services.contact.main:app --reload --port 8003
```

```powershell
.\.venv\Scripts\python.exe -m uvicorn backend.services.health.main:app --reload --port 8004
```

Each service provides interactive documentation at `/docs`. The health endpoint is `http://localhost:8004/health`.

### 4. Serve the website

In another terminal, run:

```powershell
python -m http.server 5500
```

Open `http://localhost:5500` in a browser. The frontend API URLs come from `PROFILE_API_URL`, `PROJECTS_API_URL`, and `CONTACT_API_URL` in the generated configuration.

## API routes

| Service | Method and route | Purpose |
| --- | --- | --- |
| Profile | `GET /api/profile` | Read the portfolio profile |
| Projects | `GET /api/projects` | Read project cards |
| Contact | `POST /api/contact` | Validate and save a contact message |
| Health | `GET /health` | Check API and PostgreSQL connectivity |

## Run automated tests

The tests use mocked database connections, so PostgreSQL does not need to be running:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
node --test tests\frontend.test.js
```

## Existing features

- Responsive single-page layout with navigation and project links.
- Light/dark theme toggle with saved preference.
- Scroll-to-section navigation, reveal animations, and a back-to-top button.
- Contact form validation, database persistence, and prefilled email fallback.


# Production-Ready Microservices DevOps Platform

A hands-on Cloud, DevOps, DevSecOps, and SRE project focused on transforming a traditional static portfolio website into a containerized, microservices-based application and progressively building the infrastructure required for production deployment.

The project demonstrates application development, containerization, cloud infrastructure provisioning, Kubernetes orchestration, CI/CD automation, monitoring, logging, and security integration.

**Project Status:** Phase 1 and Phase 2 completed. Remaining phases are under development.

---

## Table of Contents

1. Project Overview
2. Project Objectives
3. Architecture
4. Technology Stack
5. Microservices Overview
6. Repository Structure
7. Project Development Roadmap
8. Phase 1 – Application Preparation
9. Phase 2 – Docker and Containerization
10. Local Setup and Execution
11. Accessing the Application
12. Testing and Validation
13. Phase 3 – AWS Infrastructure with Terraform
14. Phase 4 – Kubernetes and Amazon EKS
15. Phase 5 – Helm Charts
16. Phase 6 – CI/CD with GitHub Actions
17. Phase 7 – Monitoring and Logging
18. Phase 8 – DevSecOps and Security
19. Phase 9 – Production Readiness
20. Security Practices
21. Learning Outcomes
22. Author

---

## 1. Project Overview

This project started with an existing static portfolio website and is being transformed into a cloud-native application using microservices and modern DevOps practices.

Instead of maintaining the entire application as a single static website, the application is divided into independent backend services responsible for specific functionalities.

The frontend communicates with these services through REST APIs, while PostgreSQL provides persistent data storage.

The application is initially containerized using Docker and Docker Compose. The next stages will introduce AWS infrastructure, Terraform, Kubernetes, CI/CD, observability, and DevSecOps practices.

The ultimate objective is to develop and deploy a production-oriented application that demonstrates an end-to-end DevOps workflow.

## 2. Project Objectives

- Transform a static website into a microservices-based application.
- Develop independent REST APIs using Python and FastAPI.
- Integrate PostgreSQL for persistent database storage.
- Containerize frontend and backend services using Docker.
- Orchestrate multiple containers using Docker Compose.
- Provision AWS infrastructure using Terraform.
- Deploy containerized applications using Kubernetes and Amazon EKS.
- Manage Kubernetes deployments using Helm.
- Automate application build, testing, and deployment through GitHub Actions.
- Implement monitoring, logging, and observability.
- Integrate DevSecOps tools for vulnerability scanning and infrastructure security.
- Prepare the application for production-oriented deployment.

## 3. Architecture

### Current Architecture – Docker and Microservices

The current implementation consists of an Nginx frontend, four FastAPI services, and a PostgreSQL database.

```mermaid
flowchart TB
    U[User / Browser]
    N[Nginx Frontend]

    U --> N

    N --> P[Profile Service]
    N --> PR[Projects Service]
    N --> C[Contact Service]

    P --> DB[(PostgreSQL)]
    PR --> DB
    C --> DB

    H[Health Service]

    subgraph Docker Compose
        N
        P
        PR
        C
        H
        DB
    end
```

Docker Compose manages the containers, networking, port mappings, and persistent database volume.

### Target Architecture – Cloud-Native Deployment

The following architecture represents the intended future deployment. These components will be implemented progressively.

```mermaid
flowchart TB
    U[Users]
    GH[GitHub Repository]
    CI[GitHub Actions CI/CD]
    AWS[AWS Cloud Infrastructure]
    TF[Terraform]

    U --> AWS
    GH --> CI
    CI --> AWS
    TF --> AWS

    subgraph AWS
        VPC[VPC and Networking]
        EKS[Amazon EKS]
        LB[Load Balancer]
        DB[PostgreSQL]
        MON[Monitoring and Logging]
    end

    AWS --> VPC
    VPC --> EKS
    EKS --> LB
    EKS --> DB
    EKS --> MON
```

## 4. Technology Stack

| Category | Technologies |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, FastAPI |
| Database | PostgreSQL |
| API | REST API, Uvicorn |
| Containerization | Docker, Docker Desktop |
| Container Orchestration | Docker Compose |
| Web Server | Nginx |
| Cloud Platform | AWS |
| Infrastructure as Code | Terraform |
| Container Orchestration (planned) | Kubernetes, Amazon EKS |
| Package Management | Helm |
| CI/CD | GitHub Actions |
| Monitoring | Prometheus, Grafana |
| Logging | Loki |
| Security Scanning | Trivy, Checkov |
| Version Control | Git, GitHub |

## 5. Microservices Overview

The backend application is divided into four independent services.

| Service | Responsibility | Host Port |
|---|---|---:|
| Profile | Manages personal profile information | 8001 |
| Projects | Retrieves portfolio project information | 8002 |
| Contact | Handles contact form submissions | 8003 |
| Health | Provides application health-related functionality | 8004 |

Each service has its own FastAPI application and can be started independently.

### Profile Service

Responsible for retrieving profile information, including:

- Name
- Professional role
- Location
- Professional summary

### Projects Service

Responsible for retrieving portfolio project information from PostgreSQL.

Project information includes:

- Project title
- Description
- Category
- Technologies
- Repository URL
- Display order

### Contact Service

Responsible for handling contact form submissions and storing submitted messages in PostgreSQL.

### Health Service

Provides a separate backend service for health-related application functionality.

Its available API endpoints can be inspected through its FastAPI documentation.

## 6. Repository Structure

The project currently follows this structure:

```text
portfolio-website/
│
├── backend/
│   ├── Dockerfile
│   ├── __init__.py
│   ├── common.py
│   ├── database.py
│   ├── requirements.txt
│   │
│   └── services/
│       ├── __init__.py
│       │
│       ├── profile/
│       │   ├── __init__.py
│       │   └── main.py
│       │
│       ├── projects/
│       │   ├── __init__.py
│       │   └── main.py
│       │
│       ├── contact/
│       │   ├── __init__.py
│       │   └── main.py
│       │
│       └── health/
│           ├── __init__.py
│           └── main.py
│
├── frontend/
│   └── Dockerfile
│
├── tests/
│   ├── frontend.test.js
│   ├── test_api.py
│   └── test_frontend_config.py
│
├── index.html
├── style.css
├── app.js
├── api-config.js
├── configure_frontend.py
├── aniketphoto.png
│
├── docker-compose.yml
├── .dockerignore
├── .env.example
├── .gitignore
└── README.md
```

Note: `.env` contains local configuration and is intentionally excluded from version control. `api-config.js` is generated by the frontend configuration script and is also excluded from Git.

Additional directories and configuration files will be introduced as the project progresses.

---

## 7. Project Development Roadmap

The project is divided into nine phases to maintain a structured development process.

| Phase | Description | Status |
|---|---|---|
| 1 | Application Preparation | Completed |
| 2 | Docker and Containerization | Completed |
| 3 | AWS Infrastructure with Terraform | Planned |
| 4 | Kubernetes and Amazon EKS | Planned |
| 5 | Helm Charts | Planned |
| 6 | GitHub Actions CI/CD | Planned |
| 7 | Monitoring and Logging | Planned |
| 8 | DevSecOps and Security | Planned |
| 9 | Production Readiness and Documentation | Planned |

## 8. Phase 1 – Application Preparation

**Objective:** Transform the original static portfolio application into a backend-powered application using independent microservices.

### Implementation

- Reviewed the existing portfolio website and application structure.
- Separated backend functionality into four FastAPI services.
- Integrated PostgreSQL for persistent data storage.
- Implemented environment-based database configuration.
- Removed hardcoded database credentials.
- Configured frontend API endpoints through environment variables.
- Implemented dynamic project rendering using API responses.
- Added request timeout handling and improved API error handling.
- Added backend and frontend configuration tests.

### Validation

- All four backend services start successfully.
- Profile information loads correctly.
- Projects are retrieved from PostgreSQL.
- Contact form functionality works.
- Frontend navigation and theme functionality work.
- Automated tests were executed successfully.

**Status: Completed**

## 9. Phase 2 – Docker and Containerization

**Objective:** Containerize the frontend, backend microservices, and database, and manage them through Docker Compose.

### 9.1 Docker Installation

Installed Docker Desktop on Windows and verified Docker Engine functionality.

Commands used:

```powershell
docker --version
docker compose version
docker info
```

### 9.2 Backend Dockerfile

Created `backend/Dockerfile` using Python 3.12 Slim.

The Dockerfile:

- Uses a lightweight Python base image.
- Installs backend dependencies.
- Copies backend application files.
- Exposes port 8000.
- Runs FastAPI applications using Uvicorn.

The same backend image is reused by all four backend services.

### 9.3 Frontend Dockerfile

Created `frontend/Dockerfile` using Nginx Alpine.

The frontend container:

- Uses Nginx as its web server.
- Serves HTML, CSS, and JavaScript files.
- Includes the generated frontend API configuration.
- Exposes port 80 inside the container.

### 9.4 PostgreSQL Container

Configured PostgreSQL using the official PostgreSQL Alpine image.

Implementation includes:

- Environment-based database configuration.
- Custom database and user credentials.
- Persistent named Docker volume.
- Database connectivity through the Docker network.

### 9.5 Docker Compose

Created a single `docker-compose.yml` file to manage all six containers.

| Container | Purpose |
|---|---|
| portfolio-postgres | PostgreSQL database |
| portfolio-profile | Profile API |
| portfolio-projects | Projects API |
| portfolio-contact | Contact API |
| portfolio-health | Health API |
| portfolio-frontend | Nginx frontend |

### 9.6 Docker Networking

Docker Compose creates a network that allows backend services to communicate with PostgreSQL using its service name.

The backend containers use:

```text
postgres:5432
```

The browser accesses the backend APIs through the published host ports.

### 9.7 Persistent Storage

Configured a named volume:

```yaml
volumes:
  postgres_data:
```

This keeps PostgreSQL data separate from the lifecycle of the database container.

### 9.8 Docker Ignore

Created `.dockerignore` to exclude unnecessary files from the Docker build context, including:

- `.git`
- `.env`
- `.venv`
- `__pycache__`
- `node_modules`

### 9.9 Build and Run

Build the images:

```powershell
docker compose build
```

Start all services:

```powershell
docker compose up -d
```

Verify running containers:

```powershell
docker compose ps
```

View application logs:

```powershell
docker compose logs -f
```

**Current validation results:**

- Five Docker images built successfully.
- Six containers started successfully.
- Frontend accessible through Nginx.
- Four FastAPI documentation interfaces accessible.
- Profile and project data load through the frontend.
- Contact functionality has been tested.

**Status: Completed**

---

## 10. Local Setup and Execution

Follow these steps to run the current application locally.

### Prerequisites

Install the following:

- Git
- Docker Desktop
- Python 3.12 or compatible version
- Visual Studio Code (recommended)

Docker Desktop must be running before executing Docker Compose commands.

### Step 1: Clone the Repository

```powershell
git clone https://github.com/Iamaniketray/Micro_Service_Devops_Project.git
```

Navigate into the project:

```powershell
cd Micro_Service_Devops_Project
```

### Step 2: Install Python Dependencies

The frontend configuration script uses Python and `python-dotenv`.

Install the backend dependencies:

```powershell
python -m pip install -r backend/requirements.txt
```

### Step 3: Configure Environment Variables

Create your local environment file:

```powershell
Copy-Item .env.example .env
```

Open `.env` and configure the following values:

```env
POSTGRES_DB=portfolio_db
POSTGRES_USER=portfolio_user
POSTGRES_PASSWORD=your_secure_password

DATABASE_URL=postgresql://portfolio_user:your_secure_password@localhost:5432/portfolio_db

PROFILE_API_URL=http://localhost:8001/api/profile
PROJECTS_API_URL=http://localhost:8002/api/projects
CONTACT_API_URL=http://localhost:8003/api/contact
```

Replace the example password with your own secure password.

Keep `.env` private. Never commit it to GitHub.

### Step 4: Generate Frontend API Configuration

Run:

```powershell
python configure_frontend.py
```

This generates:

```text
api-config.js
```

The generated configuration allows the frontend to identify the API endpoints.

Make sure this file exists before building the frontend Docker image.

### Step 5: Validate Docker Compose

```powershell
docker compose config
```

This validates the Compose configuration and environment variable substitutions.

### Step 6: Build Docker Images

```powershell
docker compose build
```

### Step 7: Start All Containers

```powershell
docker compose up -d
```

### Step 8: Verify Containers

```powershell
docker compose ps
```

All six services should be running.

### Step 9: View Logs

```powershell
docker compose logs -f
```

To inspect an individual service:

```powershell
docker compose logs -f profile
```

### Step 10: Stop Containers

```powershell
docker compose down
```

This stops and removes the Compose containers and network while preserving the named PostgreSQL volume.

**Warning:** Avoid `docker compose down -v` unless you intentionally want to remove the PostgreSQL volume and its stored data.

---

## 11. Accessing the Application

After starting the containers, use the following URLs.

### Frontend

| Component | URL |
|---|---|
| Portfolio Website | http://localhost:8080 |

### Backend API Documentation

| Microservice | API Documentation |
|---|---|
| Profile | http://localhost:8001/docs |
| Projects | http://localhost:8002/docs |
| Contact | http://localhost:8003/docs |
| Health | http://localhost:8004/docs |

FastAPI provides interactive Swagger documentation for inspecting and testing available API endpoints.

The actual API routes can be inspected through these documentation pages.

### Database

PostgreSQL is exposed locally on:

```text
localhost:5432
```

Inside the Docker network, backend services connect using the PostgreSQL service name.

---

## 12. Testing and Validation

Testing is performed at different levels to verify that the application works correctly.

### Application Testing

- Profile information retrieval.
- Projects retrieval.
- Contact form submission.
- Frontend navigation.
- API configuration validation.
- Frontend request handling.

### Container Testing

- Verify all six containers are running.
- Verify frontend accessibility.
- Verify all four API documentation pages.
- Verify database connectivity.
- Inspect application logs.

### Docker Commands

Check running containers:

```powershell
docker compose ps
```

View logs:

```powershell
docker compose logs -f
```

Inspect a particular container:

```powershell
docker inspect portfolio-profile
```

Check Docker images:

```powershell
docker images
```

---

# FUTURE DEVELOPMENT ROADMAP

The following phases describe the planned implementation. They are not yet completed.

## 13. Phase 3 – AWS Infrastructure with Terraform

**Objective:** Provision the cloud infrastructure required to host the application on AWS using Infrastructure as Code.

### Planned Implementation

1. AWS account and cost preparation.
2. IAM configuration and least-privilege permissions.
3. Terraform installation and configuration.
4. AWS provider configuration.
5. VPC creation.
6. Public and private subnet configuration.
7. Internet Gateway and routing.
8. Security Groups.
9. Infrastructure provisioning and validation.
10. Terraform state management.
11. Infrastructure cleanup and cost control.

### Expected Outcome

A reproducible AWS infrastructure environment managed through Terraform rather than manually creating resources.

**Status: Planned**

## 14. Phase 4 – Kubernetes and Amazon EKS

**Objective:** Deploy and manage the containerized application using Kubernetes.

### Planned Implementation

- Kubernetes fundamentals.
- Amazon EKS cluster provisioning.
- Kubernetes Deployments.
- Kubernetes Services.
- ConfigMaps and Secrets.
- Namespace management.
- Container image deployment.
- Health probes.
- Resource requests and limits.
- Application scaling.
- Ingress and external access configuration.

### Expected Outcome

The microservices application will run on Kubernetes with independent deployment and scaling capabilities.

**Status: Planned**

## 15. Phase 5 – Helm Charts

**Objective:** Simplify Kubernetes application deployment and configuration management using Helm.

### Planned Implementation

- Helm installation.
- Helm chart creation.
- Chart templates.
- Values files.
- Environment-specific configurations.
- Release management.
- Upgrade and rollback.
- Kubernetes deployment through Helm.

### Expected Outcome

A reusable and configurable Helm chart for deploying the microservices application.

**Status: Planned**

## 16. Phase 6 – CI/CD with GitHub Actions

**Objective:** Automate application testing, container image creation, and deployment.

### Planned Pipeline

```mermaid
flowchart TD
    A[Developer Pushes Code]
    B[GitHub Repository]
    C[GitHub Actions]
    D[Automated Tests]
    E[Build Docker Images]
    F[Security Scanning]
    G[Push Images to Registry]
    H[Deploy to Kubernetes]
    I[Deployment Validation]

    A --> B --> C --> D --> E --> F --> G --> H --> I
```

### Planned Implementation

- GitHub Actions workflow creation.
- Automated Python tests.
- Frontend tests.
- Docker image builds.
- Container image tagging.
- Image registry integration.
- Security scanning.
- Kubernetes deployment automation.
- Deployment validation.

### Expected Outcome

An automated CI/CD pipeline that reduces manual deployment work and improves delivery consistency.

**Status: Planned**

## 17. Phase 7 – Monitoring and Logging

**Objective:** Implement observability for application and infrastructure health.

### Planned Tools

| Tool | Purpose |
|---|---|
| Prometheus | Metrics collection |
| Grafana | Metrics visualization and dashboards |
| Loki | Log aggregation |

### Planned Implementation

- Prometheus deployment.
- Application and infrastructure metrics.
- Grafana dashboards.
- Loki log aggregation.
- Centralized log access.
- Service health monitoring.
- Resource utilization monitoring.
- Alerting configuration.

### Expected Outcome

A centralized observability setup that helps identify application failures, performance issues, and infrastructure problems.

**Status: Planned**

## 18. Phase 8 – DevSecOps and Security

**Objective:** Integrate security checks throughout the development and deployment lifecycle.

### Planned Security Tools

| Tool | Purpose |
|---|---|
| Trivy | Container image and vulnerability scanning |
| Checkov | Infrastructure as Code security scanning |

### Planned Implementation

- Container vulnerability scanning.
- Terraform security checks.
- Dockerfile security review.
- Dependency vulnerability scanning.
- IAM least-privilege practices.
- Secure secrets management.
- CI/CD security integration.
- Kubernetes security configurations.

### Expected Outcome

A security-focused delivery pipeline that identifies vulnerabilities and configuration issues before deployment.

**Status: Planned**

## 19. Phase 9 – Production Readiness and Documentation

**Objective:** Bring all implemented components together into a documented, validated, production-oriented deployment.

### Planned Implementation

- Architecture documentation.
- Infrastructure documentation.
- Deployment instructions.
- Environment configuration documentation.
- CI/CD documentation.
- Monitoring and logging documentation.
- Security documentation.
- Failure recovery procedures.
- Backup and recovery strategy.
- Cost optimization.
- Final application validation.

### Expected Outcome

A complete, reproducible, documented cloud-native DevOps project demonstrating the application lifecycle from development to deployment and operations.

**Status: Planned**

---

## 20. Security Practices

Security is considered throughout the project rather than being treated as a separate final activity.

Current practices include:

- Database credentials stored in environment variables.
- `.env` excluded from Git.
- `.env` excluded from Docker build context.
- Docker containers use isolated networking.
- PostgreSQL data stored in a persistent volume.
- Backend services use configurable database connections.

Future security improvements include:

- IAM least-privilege policies.
- Secure AWS credentials management.
- Container vulnerability scanning.
- Infrastructure security scanning.
- Kubernetes Secrets and access controls.
- CI/CD security validation.

## 21. Learning Outcomes

This project is intended to provide practical experience in:

**Application Architecture**
- Microservices architecture.
- REST API development.
- Frontend and backend integration.
- PostgreSQL database integration.

**Containerization**
- Docker images and containers.
- Dockerfiles.
- Docker Compose.
- Container networking.
- Persistent volumes.
- Nginx.

**Cloud and Infrastructure**
- AWS infrastructure.
- Terraform.
- VPC and networking.
- Infrastructure as Code.

**Container Orchestration**
- Kubernetes.
- Amazon EKS.
- Helm.
- Application scaling and deployment.

**Automation**
- GitHub Actions.
- CI/CD pipelines.
- Automated testing.
- Deployment automation.

**Observability and Security**
- Prometheus.
- Grafana.
- Loki.
- Trivy.
- Checkov.
- DevSecOps practices.

---

## 22. Author

**Aniket Kumar**

Cloud | DevOps | DevSecOps | AI/ML

- GitHub: [Iamaniketray](https://github.com/Iamaniketray)
- Project Repository: [Micro_Service_Devops_Project](https://github.com/Iamaniketray/Micro_Service_Devops_Project)

---

## Project Vision

The goal of this project is not simply to run an application inside Docker.

It is to understand and implement the complete lifecycle of a cloud-native application:

**Application Development → Microservices → Containerization → Infrastructure as Code → Kubernetes → CI/CD → Monitoring → Security → Production Readiness**

Each phase builds on the previous one, creating a practical demonstration of modern Cloud Engineering, DevOps, DevSecOps, and SRE practices.
