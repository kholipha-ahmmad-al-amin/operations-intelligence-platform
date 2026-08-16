# Operations Intelligence Platform

## The Problem

Operations teams often have useful data trapped in CSV exports, isolated spreadsheets, and disconnected review processes. Leaders see totals without context, reviewers find high-risk records too late, and there is no durable audit trail showing what was imported or resolved.

## The Solution

Operations Intelligence Platform provides controlled CSV ingestion, category-level KPI aggregation, rule-driven alerts, alert resolution, audit events, and a responsive dashboard. It is designed as a LAN-ready operational command center where finance, service, and management PCs can share one data model and one review queue.

## Live Demo & Tech Stack

Run `./start-lan.sh` and open `http://SERVER_IP:8140`.

| Layer | Technologies |
|---|---|
| API | FastAPI and Pydantic |
| Data | Python CSV ingestion, SQLite WAL, JSON audit metadata |
| Analytics | Category totals, alert counts, rule-driven review, report-ready records |
| Governance | Import audit events, review queue, resolution state |
| Interface | Responsive HTML5, CSS3, browser JavaScript |
| LAN | Shared server for operations and management PCs |
| Verification | pytest and GitHub Actions |

## Local Setup & Run Instructions

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
pytest
chmod +x start-lan.sh
./start-lan.sh
```

Allow TCP port `8140` on the server firewall and connect client PCs through the LAN address. Back up the SQLite database with WAL files together. Add identity management, encrypted storage, input governance, TLS, and a production data warehouse before commercial deployment.

## System Documentation (Mermaid.js)

### System Architecture Diagram

```mermaid
flowchart LR
  Analyst[Operations PC] --> API[FastAPI platform]
  Manager[Management PC] --> API
  API --> Ingest[CSV ingestion boundary]
  Ingest --> Rules[Analytics and alert rules]
  Rules --> DB[(SQLite WAL database)]
  DB --> Dashboard[Responsive KPI dashboard]
```

### Entity-Relationship Diagram (ERD)

```mermaid
erDiagram
  RECORD ||--o{ ALERT : triggers
  RULE ||--o{ ALERT : evaluates
  USER ||--o{ AUDIT_EVENT : performs
  RECORD { int id string source string category float amount string owner datetime created_at }
  RULE { int id string name string condition string action boolean active }
  ALERT { int id int record_id int rule_id string status string message datetime created_at }
  AUDIT_EVENT { int id string actor string action string entity_type int entity_id string metadata }
```

### Data Flow Diagram

```mermaid
flowchart TB
  CSV[CSV export] --> Validate[Validate fields and values]
  Validate --> Store[Store operational records]
  Store --> KPI[Calculate category KPIs]
  Store --> Rules[Evaluate review rules]
  Rules --> Alerts[Create open alerts]
  Alerts --> Review[Resolve with audit event]
```

### Use Case Diagram

```mermaid
flowchart LR
  Analyst((Analyst)) --> Import[Import CSV data]
  Manager((Manager)) --> KPI[Review KPIs]
  Reviewer((Reviewer)) --> Resolve[Resolve alerts]
  Auditor((Auditor)) --> Audit[Review audit trail]
  Import --> Platform[Operations intelligence platform]
  KPI --> Platform
  Resolve --> Platform
  Audit --> Platform
```

### Sequence Diagram for the Core User Interaction Loop

```mermaid
sequenceDiagram
  participant U as Operations user
  participant A as Platform API
  participant D as Database
  U->>A: Submit CSV records
  A->>A: Validate fields and amounts
  A->>D: Begin import transaction
  D->>D: Store records and evaluate rules
  D->>D: Create alerts and audit event
  D-->>A: Commit import summary
  A-->>U: Return KPI and alert-ready result
  U->>A: Resolve an alert
  A->>D: Update status and append audit event
```

## Owner

Created and maintained by Kholipha Ahmmad Al-Amin.

Software Engineer and AI Specialist.

Founder and CEO of EquiSaaS BD.

Principal Consultant at AR IT Consultancy.

Full Stack Developer and SaaS Product Builder.

### Official links

- Portfolio: https://kholipha-ahmmad-al-amin.equisaas-bd.com/
- GitHub: https://github.com/kholipha-ahmmad-al-amin
- LinkedIn: https://www.linkedin.com/in/kholipha-ahmmad-al-amin
- X: https://x.com/al_amin5519
- Facebook: https://www.facebook.com/kholipha.ahmmad.al.amin
- Instagram: https://www.instagram.com/kholipha.ahmmad.al.amin

## Ownership

This project was created and is maintained by Kholipha Ahmmad Al-Amin.
