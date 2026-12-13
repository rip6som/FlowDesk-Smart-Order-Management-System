# FlowDesk

 PROJECT IS BEING 99% VIBECODED (WRITTEN BY AI)

**A centralized workspace for customer inquiries and order management.**

FlowDesk is a Windows desktop application designed to help small businesses organize customer communication, manage requests, and streamline everyday workflows.

> **Project status:** Early development — Phase 1 completed.

---

## Overview

Small businesses often receive customer inquiries through multiple communication channels. FlowDesk aims to bring these interactions into one organized workspace.

The application follows a semi-automated approach: it helps organize incoming information while keeping important decisions under user control.

## Current Features

The project currently includes:

- Desktop application built with PySide6
- Dark user interface
- Navigation between seven application sections
- Centralized application logging
- Configurable application settings

**Note:** Database management, messaging integrations, order processing, and automation are planned but not implemented yet.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.14 | Main programming language |
| PySide6 | Desktop user interface |
| SQLite | Planned database |
| SQLAlchemy | Planned database ORM |
| Alembic | Planned database migrations |
| pytest | Planned testing |

## Application Sections

| Section | Planned Purpose |
|---|---|
| Dashboard | Overview and activity |
| Inbox | Incoming customer messages |
| Orders | Request and order management |
| Customers | Customer database |
| Automation | Workflow automation |
| Integrations | External services |
| Settings | Application configuration |

## Installation

**Requirements:** Windows and Python 3.14.

Clone the repository:

```powershell
git clone https://github.com/rip6som/FlowDesk-Smart-Order-Management-System.git
cd FlowDesk-Smart-Order-Management-System
```

Create a virtual environment:

```powershell
py -3.14 -m venv .venv
```

Install dependencies:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip install -e .
```

Run FlowDesk:

```powershell
.\.venv\Scripts\python.exe -m flowdesk
```

## Project Structure

```text
FlowDesk/
├── src/
│   └── flowdesk/
│       ├── core/
│       │   ├── config.py
│       │   └── logging.py
│       ├── ui/
│       │   ├── components/
│       │   ├── pages/
│       │   ├── styles/
│       │   ├── main_window.py
│       │   └── theme.py
│       ├── __main__.py
│       └── main.py
├── .vscode/
├── README.md
├── SPECIFICATION.md
├── pyproject.toml
└── requirements.txt
```

## Roadmap

- [x] Phase 1 — Application foundation and navigation
- [ ] Phase 2 — Database and core logic
- [ ] Phase 3 — Main application functionality
- [ ] Phase 4 — Telegram integration
- [ ] Phase 5 — Incoming message processing
- [ ] Phase 6 — Automation workflows
- [ ] Phase 7 — Gmail integration
- [ ] Phase 8 — Testing and release

## Development

FlowDesk is being developed as a modular monolithic application, with a separation between the user interface, application logic, domain models, and infrastructure.

The goal is to build a maintainable desktop application with a clear architecture and reliable data handling.

---

*FlowDesk is an independent development project.*
