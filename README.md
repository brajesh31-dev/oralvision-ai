![OralVision AI — Intelligent Screening. Explainable Insights.](site/banner.svg)

# OralVision AI

[![CI](https://github.com/brajesh31-dev/oralvision-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/brajesh31-dev/oralvision-ai/actions/workflows/ci.yml)

[Overview](#overview) · [Research](#research) · [Quick start](#quick-start) · [Testing](#testing) · [Deployment](#deployment)

## Overview

OralVision AI is an explainable AI engineering project for research with intraoral images. It brings image quality checks, experimental scores, model explanations and structured case review into one application. The study objective is to examine how image acquisition and model behavior affect experimental triage scores.

The React application includes case upload and cropping, anatomical mapping, a 3D mouth view, feedback, records, printable reports, CSV export and account controls. FastAPI handles authentication, authorization, uploads, case operations and analytics. PostgreSQL is supported through SQLAlchemy, with SQLite as the local default.

See the [architecture and API guide](docs/architecture.md) for the system diagram, active entry points, deployment and research archive inventory.

## Research

OralNet-B4 is an EfficientNet-B4 classifier with a two-class output. Preprocessing converts images to RGB, corrects EXIF orientation and normalizes to the ImageNet mean and standard deviation. Inference averages two resolutions and three views per resolution. The reported spread measures variation across those views.

Grad-CAM highlights model attention. LIME estimates the effect of individual superpixels. Grad-CAM-seeded GrabCut estimates a region outline. These visualizations have no established accuracy as lesion boundaries.

The existing internal evaluation reports an ROC-AUC of 0.826, sensitivity of 0.705 and specificity of 0.802 on 400 specialist-labelled images at threshold 0.30. The inherited registry flags possible overlap with training data. The underlying checkpoint, inputs and predictions were unavailable for reproduction. See the [model card](MODEL_CARD.md) and [data card](DATA_CARD.md).

### Medical disclaimer

Model scores are experimental. A low score does not rule out cancer. Seek professional assessment for oral health concerns. See the [medical disclaimer](MEDICAL_DISCLAIMER.md) and [privacy guidance](PRIVACY.md).

## Quick start

Use Python 3.11 and Node 22. In the first terminal, from the repository root:

```sh
python -m venv .venv
# Activate .venv with your shell. On PowerShell use .venv/Scripts/Activate.ps1.
python -m pip install -r oralaid_app/requirements-api.txt --extra-index-url https://download.pytorch.org/whl/cpu
cd oralaid_app
python -m uvicorn app_fastapi:app --host 127.0.0.1 --port 8000
```

In a second terminal:

```sh
cd frontend
npm ci
npm run dev
```

Open http://localhost:5173 and check http://localhost:8000/api/health and http://localhost:8000/api/ready. The API documentation is available at http://localhost:8000/docs in local development.

### Checkpoint setup

Place an authorized `final_efficientnet_b4_oral_cancer.pth` in the root `models/` directory or set `ORALAID_MODEL_DIR`. The artifact must match the SHA-256 in the registry or an independently verified `ORALAID_CLASSIFIER_SHA256` you configure. If using `ORALAID_CLASSIFIER_URL`, provide an approved HTTPS source and independently verify its digest. Restart the service and check `model_ready` before running inference.

The API starts without weights. Inference requests return HTTP 503 while `model_ready` is false. Use the test suite's synthetic fixtures to exercise software behavior.

## Testing

```sh
python -m pip install -r oralaid_app/requirements-dev.txt --extra-index-url https://download.pytorch.org/whl/cpu
cd oralaid_app
python -m pytest -q tests
python -m ruff check .
```

From `frontend/`, run `npm test`, `npm run typecheck`, `npm run build` and `npm audit`. API tests use a deterministic fake engine. Real-model tests skip if a verified checkpoint is unavailable.

## Deployment

The [static project website](https://brajesh31-dev.github.io/oralvision-ai/) describes the research and does not accept images. For the full application, see [Docker and Compose deployment](docs/architecture.md#api-and-deployment). Configure a unique secret, explicit origins and protected database and image storage. See the [security policy](SECURITY.md).

## Project maintenance

See the [changelog](CHANGELOG.md), [roadmap](ROADMAP.md), [contributing guide](CONTRIBUTING.md) and [support guide](SUPPORT.md).

Brajesh Kumar maintains OralVision AI. The workspace's inherited README referenced Karthik-099/oral-cancer-detection. See [NOTICE](NOTICE.md) and [LICENSE](LICENSE) for scope and attribution.
