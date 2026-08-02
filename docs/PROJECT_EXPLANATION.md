# Project Explanation

**CRMForge AI** was designed and implemented by **Arsim Shefkiu**, founder of [DesignHubMK](https://www.designhubmk.com), as a portfolio-grade full-stack business application.

The product addresses a familiar sales-operations problem: lead information, qualification signals, deal progress, tasks, and outreach often live in disconnected tools. CRMForge brings those workflows into one focused CRM with lead management, pipeline visibility, explainable qualification scoring, and AI-assisted communication.

The application uses FastAPI, Pydantic, SQLAlchemy, SQLite or PostgreSQL-compatible configuration, and a responsive browser dashboard. Lead intelligence evaluates organization size, declared budget, and engagement to produce a transparent score, a hot/warm/cold classification, and human-readable reasons. The outreach service generates a professional draft that can be reviewed before use.

I implemented the complete project, including the dashboard, backend APIs, database models, lead-scoring logic, deal pipeline, email drafting workflow, automated tests, Docker configuration, GitHub Actions CI, security notes, and technical documentation. The core demonstration operates without paid API access so hiring teams can run it immediately.

The primary design challenge was balancing AI-assisted functionality with predictable business behavior. I addressed this by making qualification logic explainable and deterministic, separating services cleanly, and keeping every workflow reviewable. The result demonstrates full-stack ownership, data modeling, API development, business logic, responsive UI work, testing, and deployment readiness.

**Author:** Arsim Shefkiu  
**Portfolio:** [www.designhubmk.com](https://www.designhubmk.com)
