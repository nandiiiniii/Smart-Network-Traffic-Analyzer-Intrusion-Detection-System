# Deployment Guide

1. Provision an AWS EC2 instance with Docker and Docker Compose.
2. Clone the repository and create `.env` from `.env.example`.
3. Replace `SECRET_KEY`, database password, CORS origins, and host names.
4. Start the stack:

```bash
docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d --build
```

5. Configure DNS to point at the EC2 public IP.
6. Install Certbot on the host or use an ACME sidecar for Let's Encrypt certificates.
7. Mount generated certificates into the Nginx container and update `docker/nginx.conf`.

Backups should include PostgreSQL dumps, Redis snapshots if operationally important, `.env` outside Git, and saved ML models.
