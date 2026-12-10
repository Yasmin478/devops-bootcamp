# Project 08: Quote API (Flask + Docker + AWS EC2)
Live Demo: http://16.179.67.206/

## Overview

A lightweight REST API built with Flask and Docker that serves random motivational quotes through HTTP endpoints.

The application is containerized using Docker and deployed on an AWS EC2 Ubuntu instance, making it publicly accessible over HTTP.

## Live Deployment

**Public URL:** http://16.179.67.206/

**Docker Hub Image:** `yasmin478/quote-api:v2`

The application is served using Gunicorn inside the Docker container.

## Features

- REST API built with Flask
- Random motivational quote generation
- Health check endpoint
- JSON API responses
- Docker containerization
- Gunicorn application server
- AWS EC2 deployment
- Public HTTP access
- Container restart policy

## Tech Stack

- Python
- Flask
- Gunicorn
- Docker
- Docker Hub
- AWS EC2
- Ubuntu Linux
- GitHub Actions
- HTTP / REST APIs

## API Routes

### Home Route

`GET /`

Returns API information and available endpoints.

### Random Quote

`GET /random`

Returns a randomly selected motivational quote with its author.

### Health Check

`GET /health`

Returns the application health status.

Example response:

```json
{
  "status": "healthy"
}
```

## Project Structure

```text
project-08-quote-api/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

## Run Locally

Activate the virtual environment:

```bash
source venv/bin/activate
```

Run the Flask application:

```bash
python3 app.py
```

Access:

`http://localhost:5000`

## Run with Docker

Build the image:

```bash
docker build -t quote-api:local .
```

Run the container:

```bash
docker run -d \
  --name quote-api \
  -p 5000:5000 \
  quote-api:local
```

Test the API:

```bash
curl http://localhost:5000/
curl http://localhost:5000/random
curl http://localhost:5000/health
```

## Docker Hub

The updated Docker image is published on Docker Hub.

```text
yasmin478/quote-api:v2
```

Pull the image:

```bash
docker pull yasmin478/quote-api:v2
```

## AWS EC2 Deployment

The application was deployed on an Ubuntu EC2 instance using Docker.

Deployment steps:

1. Launched an AWS EC2 instance.
2. Configured SSH access through an AWS Security Group.
3. Installed Docker on the Ubuntu server.
4. Pulled the application image from Docker Hub.
5. Ran the container with an automatic restart policy.
6. Configured inbound HTTP access through port 80.
7. Verified the publicly accessible API endpoints.

Container deployment command:

```bash
docker run -d \
  --name quote-api \
  --restart unless-stopped \
  -p 80:5000 \
  yasmin478/quote-api:v2
```

The API is accessible through the EC2 public IPv4 address.

## CI/CD

The project includes a GitHub Actions workflow for Docker image automation.

The workflow includes:

- Building Docker images.
- Authenticating with Docker Hub using GitHub Secrets.
- Publishing images to Docker Hub.

Pipeline flow:

```text
GitHub Push
     |
     v
GitHub Actions
     |
     v
Docker Build
     |
     v
Docker Hub Push
```

## Networking and Troubleshooting

Concepts practised:

- `localhost` vs `0.0.0.0`
- Docker port mapping
- Container networking
- AWS Security Groups
- SSH connectivity
- Public vs internal network access
- HTTP connectivity testing
- Container inspection using `docker ps`
- Application logs using `docker logs`
- Troubleshooting connection timeouts

## Key Learnings

- Building REST APIs with Flask.
- Containerizing Python applications.
- Using Gunicorn as an application server.
- Building and publishing Docker images.
- Deploying containerized applications on AWS EC2.
- Configuring cloud network access and security groups.
- Managing Docker containers and restart policies.
- Troubleshooting Linux, Docker, and networking issues.
- Automating Docker builds and publishing with GitHub Actions.

## Future Improvements

- Add structured application logging.
- Introduce HTTPS using a domain and reverse proxy.
- Add monitoring and metrics.
- Add automated deployment to AWS.
- Explore Kubernetes deployment using Helm.

## Author

**Yasmin Ara Islam**

A hands-on DevOps portfolio project demonstrating REST API development, Docker containerization, CI/CD automation, and cloud deployment using AWS EC2.