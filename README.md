# CRMForge AI

[![CI](https://github.com/fullstackwithai/crmforge-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/fullstackwithai/crmforge-ai/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.12-3776AB)
![FastAPI](https://img.shields.io/badge/FastAPI-0.116%2B-009688)
![License](https://img.shields.io/badge/license-MIT-blue)

A full-stack AI CRM with leads, companies, deals, tasks, notes, AI drafting, lead scoring, and sales analytics.

## Why this project matters

This repository demonstrates complete full-stack ownership: product UX, backend APIs, database design, business logic, AI-assisted workflows, automated tests, Docker, CI, and technical documentation.

## Quick start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open `http://localhost:8000`. API documentation is available at `/docs`.

## Engineering highlights

- FastAPI and typed request/response contracts
- SQLAlchemy persistence with SQLite and PostgreSQL-compatible configuration
- Responsive browser UI
- Deterministic AI behavior that works without paid API access
- Dockerized runtime
- Automated API tests
- GitHub Actions CI
- Clear security and production-scope notes

## Author

**Arsim Shefkiu**  
AI Software Engineer | Full-Stack Developer | SaaS & Automation
