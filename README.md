[![OralVision AI — Intelligent Screening. Explainable Insights.](site/banner.svg)](https://brajesh31-dev.github.io/oralvision-ai/)

# OralVision AI

**Intelligent Screening. Explainable Insights.**

[![GitHub Pages](https://github.com/brajesh31-dev/oralvision-ai/actions/workflows/pages.yml/badge.svg?branch=main)](https://brajesh31-dev.github.io/oralvision-ai/)
[![CI](https://github.com/brajesh31-dev/oralvision-ai/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/brajesh31-dev/oralvision-ai/actions/workflows/ci.yml)
[![Security checks](https://github.com/brajesh31-dev/oralvision-ai/actions/workflows/security.yml/badge.svg?branch=main)](https://github.com/brajesh31-dev/oralvision-ai/actions/workflows/security.yml)

**[Visit the live project website](https://brajesh31-dev.github.io/oralvision-ai/)** · **[Download v1.0.0-rc.1](https://github.com/brajesh31-dev/oralvision-ai/releases/tag/v1.0.0-rc.1)**

## 🧭 Contents

1. [Research workflow](#research-workflow) and [model evidence](#model-evidence)
2. [Architecture and project layout](#architecture)
3. [Local research setup](#run-locally) and [checkpoint setup](#checkpoint-setup)
4. [API](#api) and [verification](#verification)
5. [Deployment and existing prerelease](#deployment)
6. [Project maintenance](#project-maintenance)

OralVision AI is an explainable AI research platform for intraoral images. It combines image quality checks, experimental model scores, visual explanations, and structured case review.

| Where | What you can do |
| --- | --- |
| [Live GitHub Pages site](https://brajesh31-dev.github.io/oralvision-ai/) | Browse the React website, including its platform, models, and documentation pages. Accounts and image analysis require a running backend. |
| Local research application | Register an account, manage research cases and records, and explore anatomical maps, reports, and reviewer feedback. Image analysis requires a verified checkpoint. |
| [GitHub prerelease](https://github.com/brajesh31-dev/oralvision-ai/releases/tag/v1.0.0-rc.1) | Download the static site archive and its SHA-256 checksum. |

> **Research use only.** Model outputs are experimental. A low score does not rule out cancer. Seek professional assessment for oral health concerns. See the [medical disclaimer](MEDICAL_DISCLAIMER.md) and [privacy policy](PRIVACY.md).

## Research workflow

1. **Prepare the image.** The research app supports image upload, cropping, and anatomical site selection using a 2D map or interactive 3D view. The API checks JPEG, PNG, and WebP content, applies EXIF orientation, and screens for unsuitable dimensions, blur, and exposure.
2. **Generate an experimental score.** OralNet-B4 uses a two-class EfficientNet-B4 classifier. It averages three transformed views at each of two resolutions, 300 and 380 pixels. The spread measures variation across the six views. It has no established interpretation as clinical uncertainty.
3. **Inspect the explanation.** Grad-CAM highlights regions associated with the model output. LIME estimates how image superpixels influence the score. Grad-CAM-seeded GrabCut produces a weak localization outline. These visualizations have no established accuracy as lesion boundaries.
4. **Review the case.** Authorized users can record feedback, revisit records, and export case summaries. Use synthetic images for development and approved datasets for research.

### Model evidence

The inherited registry reports an internal ROC-AUC of **0.826**, sensitivity of **0.705**, and specificity of **0.802** on **400 specialist-labelled images** at a threshold of **0.30**. The evaluation may overlap with training data. The inputs, checkpoint, and raw predictions were unavailable for independent reproduction. See the [model card](MODEL_CARD.md) and [data card](DATA_CARD.md).

## Architecture

```mermaid
flowchart LR
    UI["React research app"] --> API["FastAPI"]
    API --> DB[("SQLite or PostgreSQL")]
    API --> MEDIA["Protected image storage"]
    API --> QUALITY["Image quality checks"]
    QUALITY --> MODEL["OralNet-B4"]
    MODEL --> EXPLAIN["Grad-CAM, LIME, GrabCut"]
    MODEL --> API
    EXPLAIN --> API
```

| Path | Purpose |
| --- | --- |
| [site/](site/) | Standalone static overview included in the research preview archive |
| [frontend/](frontend/) | React and TypeScript research application |
| [oralaid_app/app_fastapi.py](oralaid_app/app_fastapi.py) | API, authentication, case workflows, and database access |
| [oralaid_app/inference/](oralaid_app/inference/) | Image preprocessing, checkpoint verification, inference, explanation, and evaluation |
| [deploy/](deploy/) | Docker, Compose, PostgreSQL, and Caddy configuration |
| [src/](src/) and [tool/](tool/) | Historical training, preprocessing, and annotation scripts |
| [oral_cancer_detection/](oral_cancer_detection/README.md) | Archived local reference; no image uploads, model loading, or predictions |

See the [architecture and API guide](docs/architecture.md) for deployment details and the research archive inventory.

## Run locally

Use **Git**, **Python 3.11**, and **Node.js 22**. Clone the repository and start the API from the project directory.

```sh
git clone https://github.com/brajesh31-dev/oralvision-ai.git
cd oralvision-ai
python -m venv .venv
```

Activate the environment with `source .venv/bin/activate` on macOS or Linux, or `.\.venv\Scripts\Activate.ps1` in PowerShell. Then install the API dependencies and start the service.

```sh
python -m pip install -r oralaid_app/requirements-api.txt --extra-index-url https://download.pytorch.org/whl/cpu
cd oralaid_app
python -m uvicorn app_fastapi:app --host 127.0.0.1 --port 8000
```

In a second terminal, from the repository root:

```sh
cd frontend
npm ci
npm run dev
```

Open [the local frontend](http://localhost:5173), [API health](http://localhost:8000/api/health), or [interactive API documentation](http://localhost:8000/docs). SQLite is the local default.

### Checkpoint setup

1. Put an authorized `final_efficientnet_b4_oral_cancer.pth` under the repository's `models/` directory, or point `ORALAID_MODEL_DIR` to the directory holding it.
2. Verify its SHA-256 against the [model registry](oralaid_app/inference/registry.py). To use a different approved checkpoint, set its independently verified digest in `ORALAID_CLASSIFIER_SHA256`. An approved HTTPS download can be configured with `ORALAID_CLASSIFIER_URL`.
3. Restart the API and confirm `"model_ready": true` on [API health](http://localhost:8000/api/health).

The app and API can start with an empty model directory. Inference returns HTTP 503 until a verified checkpoint loads. The release archive contains static website files.

## API

| Route | Purpose |
| --- | --- |
| `GET /api/health` | Service liveness and model availability |
| `GET /api/ready` | Database readiness and model availability |
| `GET /api/models` | Model registry and research thresholds |
| `POST /api/auth/register` and `POST /api/auth/login` | Account creation and session access |
| `POST /api/cases` and `GET /api/cases` | Create and retrieve authorized cases |
| `POST /api/cases/{id}/lime` | Request a case explanation |
| `GET /api/cases/export.csv` | Download an authorized case export |

Use `/docs` for Swagger UI or `/openapi.json` for the schema. Production hides these paths by default. Treat signed image URLs and case exports as private. See the [security policy](SECURITY.md).

## Verification

The [CI run for v1.0.0-rc.1](https://github.com/brajesh31-dev/oralvision-ai/actions/runs/48122961664) passed the frontend, backend, Docker, and k6 smoke checks. The [security checks](https://github.com/brajesh31-dev/oralvision-ai/actions/runs/48122961211) and [Pages deployment](https://github.com/brajesh31-dev/oralvision-ai/actions/runs/48122961535) passed on the same revision.

| Check | Prerelease result |
| --- | --- |
| Backend | 32 passed. Four trained-model tests skipped because weights were unavailable. |
| Frontend | 12 passed. TypeScript and the production build passed. |
| Docker and k6 | 241 requests, zero failures, and 8.79 ms p95 on the CI runner with inference disabled. |
| Model evaluation | No new model performance measured. |

To run the backend checks, use the activated virtual environment from the repository root.

```sh
python -m pip install -r oralaid_app/requirements-dev.txt --extra-index-url https://download.pytorch.org/whl/cpu
cd oralaid_app
python -m pytest -q tests
python -m ruff check .
```

From `frontend/`, run `npm test`, `npm run typecheck`, and `npm run build`. The API suite uses synthetic images and a deterministic fake engine.

## Deployment

**GitHub Pages** builds [frontend/](frontend/) through the [Pages workflow](.github/workflows/pages.yml). The deployment serves the public React site at [brajesh31-dev.github.io/oralvision-ai](https://brajesh31-dev.github.io/oralvision-ai/). See [how to connect a hosted FastAPI instance](docs/architecture.md#connect-github-pages-to-the-backend) for accounts and inference.

**Docker** packages the API and built React app together. The [deployment guide](docs/architecture.md#api-and-deployment) covers the Docker image, Compose configuration, Caddy HTTPS, secrets, and storage.

**Release assets** include the [static website ZIP](https://github.com/brajesh31-dev/oralvision-ai/releases/download/v1.0.0-rc.1/oralvision-ai-static-v1.0.0-rc.1.zip) and [SHA-256 checksums](https://github.com/brajesh31-dev/oralvision-ai/releases/download/v1.0.0-rc.1/SHA256SUMS.txt). Public branding is also available as a [version-pinned logo](https://cdn.jsdelivr.net/gh/brajesh31-dev/oralvision-ai@v1.0.0-rc.1/site/logo.svg) and [banner](https://cdn.jsdelivr.net/gh/brajesh31-dev/oralvision-ai@v1.0.0-rc.1/site/banner.svg).

## Project maintenance

OralVision AI is maintained by **Brajesh Kumar**. [Portfolio](https://brajesh31.com) · [GitHub profile](https://github.com/brajesh31-dev)

[Contributing](CONTRIBUTING.md) · [Support](SUPPORT.md) · [Changelog](CHANGELOG.md) · [Roadmap](ROADMAP.md) · [Citation](CITATION.cff)

The [MIT license](LICENSE) applies to eligible new contributions. Existing source and assets retain their applicable terms. See the [attribution notice](NOTICE.md).
