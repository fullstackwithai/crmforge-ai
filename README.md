<div align="center">

# CRMFORGE AI

### Intelligent Sales CRM & Pipeline Automation

**Lead intelligence. Deal visibility. Explainable scoring. AI-assisted outreach.**

[![Portfolio](https://img.shields.io/badge/portfolio-DesignHubMK-0A66C2?style=flat-square)](https://www.designhubmk.com)
![Focus](https://img.shields.io/badge/focus-Sales%20CRM-2E8B57?style=flat-square)
![Architecture](https://img.shields.io/badge/architecture-Full--Stack%20SaaS-5B4B8A?style=flat-square)
![Status](https://img.shields.io/badge/status-Active%20Development-0A66C2?style=flat-square)

**Turn pipeline data into clearer sales action.**

</div>

---

[![CI](https://github.com/fullstackwithai/crmforge-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/fullstackwithai/crmforge-ai/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.12-3776AB)
![FastAPI](https://img.shields.io/badge/FastAPI-0.116%2B-009688)
![SQLAlchemy](https://img.shields.io/badge/ORM-SQLAlchemy-D71F00)
![License](https://img.shields.io/badge/license-MIT-blue)

**CRMForge AI** is a full-stack sales CRM that combines lead management, deal tracking, pipeline analytics, explainable qualification scoring, task workflows, and AI-assisted outreach.

It was created as a focused business-software portfolio project showing complete ownership across frontend UX, backend APIs, persistence, business logic, automation, testing, and deployment.

## Product capabilities

- Manages leads, companies, deals, tasks, and notes
- Calculates explainable lead scores from company size, budget, and engagement
- Classifies opportunities as hot, warm, or cold
- Tracks pipeline value, deal stage, and probability
- Generates professional sales-outreach drafts
- Presents live CRM metrics in a responsive dashboard
- Operates without paid AI access through deterministic local workflows

## Architecture

```mermaid
flowchart LR
    UI[Responsive CRM Dashboard] --> API[FastAPI]
    API --> Leads[Lead Management]
    API --> Scoring[Lead Intelligence]
    API --> Deals[Deal Pipeline]
    API --> Outreach[AI Outreach Drafting]
    Leads --> DB[(SQLite / PostgreSQL)]
    Deals --> DB
    Scoring --> Leads
```

## Engineering highlights

- FastAPI backend with typed Pydantic request models
- SQLAlchemy persistence with SQLite and PostgreSQL-compatible configuration
- Explainable, deterministic lead-scoring service
- Responsive sales dashboard
- Clean separation of API, persistence, and AI services
- Automated API tests
- Dockerized runtime
- GitHub Actions CI
- Security and production-hardening documentation

## API surface

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/api/health` | Service health |
| `GET` | `/api/dashboard` | CRM and pipeline metrics |
| `GET` | `/api/leads` | List leads with qualification scores |
| `POST` | `/api/leads` | Create and score a lead |
| `GET` | `/api/deals` | List pipeline deals |
| `POST` | `/api/ai/draft-email` | Generate an outreach draft |

## Quick start

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open `http://localhost:8000`. Interactive API documentation is available at `http://localhost:8000/docs`.

## Recommended demo

1. Review live dashboard metrics.
2. Inspect hot and warm leads with explanation signals.
3. Create a highly qualified lead through the API.
4. Generate a personalized outreach email.
5. Review the active deal pipeline.

## Testing

```bash
pytest -q
```

The suite covers service health, dashboard aggregation, lead creation and scoring, and AI-assisted email drafting.

See [Project Explanation](docs/PROJECT_EXPLANATION.md) and [Security Policy](SECURITY.md).

---

## Author

**Arsim Shefkiu**  
**AI Software Engineer · Full-Stack Developer · SaaS & Automation**

Founder of **DesignHubMK**, building AI-powered software, automation systems, and full-stack digital products.

[![DesignHubMK](https://img.shields.io/badge/DesignHubMK-Website-555555?logo=googlechrome&logoColor=white)](https://www.designhubmk.com)
[![Instagram](https://img.shields.io/badge/Instagram-%40designhub__mk-E4405F?logo=instagram&logoColor=white)](https://www.instagram.com/designhub_mk/)
[![GitHub](https://img.shields.io/badge/GitHub-fullstackwithai-181717?logo=github&logoColor=white)](https://github.com/fullstackwithai)

**Website:** https://www.designhubmk.com  
**Instagram:** @designhub_mk

---

<div align="center">

## CRMForge AI

**Turn pipeline data into clearer sales action.**

Built by **Arsim Shefkiu · DesignHubMK**

</div>
