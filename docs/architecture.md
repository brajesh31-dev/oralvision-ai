# Architecture and repository audit

| Area | Active path | Findings |
|---|---|---|
| Research UI | `frontend/` | React application with guarded case routes, account management, reports, analytics and anatomical mapping |
| API and data | `oralaid_app/app_fastapi.py` | FastAPI, SQLAlchemy, SQLite or PostgreSQL. Schema creation remains startup-driven and versioned migrations are pending |
| Inference | `oralaid_app/inference/` | EfficientNet-B4, multi-scale views, Grad-CAM, LIME-style perturbation and GrabCut |
| Active deployment | `deploy/Dockerfile`, `deploy/docker-compose.yml` | One image serves the UI and API, with optional PostgreSQL and HTTPS through Caddy |
| Research archive | `src/`, `tool/`, `oral_cancer_detection/`, legacy Flask entry points | Historical training, annotation, and desktop experiments retain their existing structure. Audit their dependencies before running |
| Static publication | `frontend/`, `site/` | GitHub Pages serves the public React frontend. The prerelease archive contains the standalone overview from `site/`. |

```mermaid
flowchart LR
  Browser --> API[FastAPI]
  API --> Store[(SQLite or PostgreSQL)]
  API --> Media[Private image storage]
  API --> Gate[Format and image quality checks]
  Gate --> Model[OralNet-B4]
  Model --> Scores[Experimental scores]
  Model --> GradCAM
  GradCAM --> GrabCut
  Model --> LIME
  Scores --> API
```

The FastAPI process separates liveness at `/api/health`, database readiness at `/api/ready`, and model readiness through the `model_ready` field. Inference returns HTTP 503 until a verified model is loaded. Authenticated record and dashboard functionality can start with an empty model directory.

## API and deployment

Interactive API documentation is available at `/docs` on the backend, with its OpenAPI schema at `/openapi.json`. Use bearer sessions for accounts and cases. Use the case endpoint to obtain short-lived signed image URLs. Prefer SQLite for a local instance and PostgreSQL for a hosted deployment.

```sh
docker build -f deploy/Dockerfile -t oralvision-ai .
docker run --rm -p 127.0.0.1:8000:8000 --env-file .env oralvision-ai
```

Set a unique `ORALAID_SECRET_KEY` of at least 32 characters in `.env` before startup. Configure `DATABASE_URL` and explicit `ORALAID_CORS_ORIGINS` where required. For HTTPS and persistent storage, copy `deploy/.env.example` to `deploy/.env`, provide current deployment values, then run `docker compose -f deploy/docker-compose.yml --env-file deploy/.env up --build`. Verify `/api/health` and `/api/ready` before exposing an instance. Back up and validate both databases and image storage before an upgrade.

### Connect GitHub Pages to the backend

1. Run the FastAPI service on an HTTPS host using the Docker deployment above. Set `ORALAID_CORS_ORIGINS=https://brajesh31-dev.github.io` on the backend. The browser origin excludes the repository path.
2. Verify that `/api/health` and `/api/ready` return JSON at the API origin. Check `model_ready` separately to verify inference availability.
3. Set the GitHub Actions repository variable `ORALVISION_API_URL` to the backend's HTTPS origin, then rerun the GitHub Pages workflow. The public frontend calls the original FastAPI endpoints directly. Without that variable, Pages serves the public preview.

The API origin is public build configuration. Keep secrets and database credentials only on the backend.
