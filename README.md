# Three-Tier Task Manager with Jenkins CI/CD and Selenium

**Danyal Ahmad - FA23-BCS-075**  
DevOps and Cloud Computing - Lab Assignment

| Tier | Technology | Port |
|------|------------|------|
| Frontend | Nginx (static HTML/JS, proxies `/api` to the backend) | 80 |
| Backend | Node.js / Express REST API | 5000 |
| Database | PostgreSQL 15 | 5432 (internal) |

## Run locally
```bash
docker compose up -d --build
docker compose ps
curl http://localhost/api/health
```

## Tests
Selenium tests live in `tests/` and run with pytest in headless Chrome:
```bash
python -m pytest tests -v
```

## CI/CD
The `Jenkinsfile` checks out the code, builds the images, deploys with Docker Compose,
waits for the health check and runs the Selenium tests on every build.
