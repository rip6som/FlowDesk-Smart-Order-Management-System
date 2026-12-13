# FlowDesk
## Software Requirements Specification (SRS)

**Project:** FlowDesk  
**Version:** 1.0  
**Type:** Windows Desktop Application  
**Category:** Business Automation / CRM / Order Management  
**Primary Language:** Python  
**Development Environment:** Cursor IDE

---

# 1. Project Overview

## 1.1. Description

FlowDesk is a desktop application designed to collect, organize, analyze and manage incoming customer inquiries and orders from multiple communication channels.

The application provides a centralized workspace where business owners can manage customer requests without switching between different platforms.

Supported communication channels:

- Telegram Bot
- Email (Gmail API)
- Website Forms (future integration)

FlowDesk automatically collects incoming messages, identifies relevant information, creates structured requests and presents them to the user.

The system uses semi-automatic processing: it can recognize information and suggest actions, but important changes must be confirmed by the user.

## 1.2. Main Goals

1. Centralize incoming customer requests.
2. Reduce manual work when processing orders.
3. Automatically extract customer and order information.
4. Track request statuses and response times.
5. Maintain a customer database.
6. Provide useful business statistics.
7. Offer a clean and intuitive desktop interface.

## 1.3. Target Audience

Small businesses, freelancers and independent online sellers who receive customer requests through multiple communication channels.

---

# 2. Technology Stack

Use the following technologies:

| Technology | Purpose |
|---|---|
| Python 3.12+ | Main programming language |
| PySide6 | Desktop graphical interface |
| SQLite | Local database |
| SQLAlchemy 2.0 | Database ORM |
| Alembic | Database migrations |
| Pydantic | Data validation |
| httpx | HTTP requests and API communication |
| python-telegram-bot | Telegram integration |
| Google Gmail API | Email integration |
| keyring | Secure credential storage |
| pytest | Automated testing |
| pytest-qt | GUI testing |
| PyInstaller | Windows executable packaging |

### Architecture

Use a modular layered architecture.

Separate the application into:

- Presentation Layer — user interface.
- Application Layer — business logic and use cases.
- Domain Layer — core entities and rules.
- Infrastructure Layer — database, APIs and integrations.

The UI must never communicate directly with Telegram or Gmail APIs. All external communication must go through dedicated integration services.

Do not implement unnecessary microservices. The application should remain a modular monolith.

---

# 3. Application Structure

## 3.1. Main Navigation

The application must have a persistent sidebar with the following sections:

1. Dashboard
2. Inbox
3. Orders
4. Customers
5. Automation
6. Integrations
7. Settings

The sidebar should display the application logo and name.

Include a small connection indicator for integrations.

## 3.2. Dashboard

The Dashboard is the main overview of the business.

Display the following statistics:

- Total requests.
- New requests.
- Requests awaiting a response.
- Requests currently processing.
- Completed orders.
- Cancelled orders.

Additional elements:

**Request Activity Chart**
- Number of incoming requests over time.
- Selectable time ranges: 7 days, 30 days, 90 days.

**Channel Distribution**
- Telegram requests.
- Email requests.
- Website requests.

**Recent Activity**
- Latest incoming requests.
- Recently updated orders.
- Latest customer interactions.

**Attention Required**
- Requests waiting for a response.
- Requests with overdue response timers.
- Processing errors.

All statistics must be calculated from actual database records, not hardcoded demo values.

---

# 4. Inbox

## 4.1. Purpose

Inbox displays incoming customer messages from all connected communication channels.

Every incoming message must be stored in the database.

## 4.2. Message List

Each message entry should display:

- Customer name.
- Message preview.
- Communication channel.
- Received date and time.
- Read/unread indicator.
- Associated request status.

Provide filtering by:

- Channel.
- Read status.
- Date.
- Customer.
- Request status.

Provide a search field.

## 4.3. Message Details

When selecting a message, display:

- Full message content.
- Customer information.
- Communication source.
- Received timestamp.
- Related messages.
- Associated request.

Users should be able to create a request from a message manually if automatic processing does not recognize it.

## 4.4. Reply Functionality

Users should be able to reply to customers directly from FlowDesk.

For the first release:
- Telegram replies must be supported.
- Email replies can be implemented in the email integration phase.
- Replies must be sent only after the user presses Send.

Display sending status:
- Draft
- Sending
- Sent
- Failed

Never automatically send AI-generated messages.

---

# 5. Orders / Requests

## 5.1. Purpose

This section manages all customer inquiries and orders.

A request is a structured record created from one or more incoming messages.

Not every message is necessarily an order. The application must support general inquiries as well.

## 5.2. Request Statuses

Implement the following statuses:

- NEW
- IN_PROGRESS
- WAITING_FOR_REPLY
- WAITING_FOR_CUSTOMER
- COMPLETED
- CANCELLED

Status descriptions:

NEW — A new request has been received.

IN_PROGRESS — The user is currently processing the request.

WAITING_FOR_REPLY — The business needs to respond to the customer.

WAITING_FOR_CUSTOMER — The business has replied and is waiting for the customer.

COMPLETED — The request has been completed.

CANCELLED — The request has been cancelled.

Users must be able to change statuses manually.

## 5.3. Request Information

Each request should contain:

- Unique request ID.
- Customer.
- Title.
- Description.
- Request type.
- Status.
- Priority.
- Source channel.
- Creation date.
- Last updated date.
- Assigned person (optional).
- Internal notes.
- Related messages.

Optional order information:

- Product or service.
- Quantity.
- Price.
- Currency.
- Additional order details.

Do not require product information for general inquiries.

## 5.4. Request Views

Implement two views:

**Table View**
- Sortable columns.
- Search.
- Filters.
- Status indicators.

**Kanban View**
- Columns based on request statuses.
- Request cards.
- Drag-and-drop status changes.

Every status change must be saved to the database and recorded in the activity history.

---

# 6. Customers

## 6.1. Customer Database

Maintain a centralized customer database.

Each customer should contain:

- Unique ID.
- Full name.
- Email address (optional).
- Telegram username (optional).
- Telegram user ID (optional).
- Phone number (optional).
- First contact date.
- Last interaction date.
- Internal notes.

## 6.2. Customer Details

The customer profile must display:

- Contact information.
- All associated requests.
- Previous messages.
- Order history.
- Total number of requests.
- Last interaction.

## 6.3. Duplicate Detection

When a new message arrives, attempt to identify an existing customer.

Use available identifiers:
1. Telegram user ID.
2. Email address.
3. Other verified identifiers.

Do not automatically merge customers based only on similar names.

If a possible duplicate is detected, display a suggestion for manual confirmation.

---

# 7. Semi-Automatic Message Processing

This is one of the most important features of FlowDesk.

## 7.1. Processing Pipeline

When a new message arrives:

1. Receive the message.
2. Validate the incoming data.
3. Store the original message.
4. Identify the communication channel.
5. Identify or create the customer.
6. Analyze the message.
7. Extract available order information.
8. Generate a request draft.
9. Display the draft for user confirmation.

The original message must always remain unchanged.

## 7.2. Information Extraction

The system should attempt to recognize:

- Customer name.
- Product or service.
- Quantity.
- Product variations.
- Requested date.
- Contact information.
- Main request.
- Request type.

Example incoming message:

"Hello! I would like to order 3 black hoodies in size L. My name is Alex."

Expected extracted information:

Customer: Alex

Request type: ORDER

Product: Hoodie

Quantity: 3

Color: Black

Size: L

## 7.3. Confirmation Interface

After processing, display a review window containing:

- Original message.
- Detected customer.
- Extracted information.
- Suggested request title.
- Suggested request type.
- Suggested priority.
- Suggested status.

Provide three actions:

- Confirm — create the request.
- Edit — modify extracted information before saving.
- Ignore — dismiss the suggestion without deleting the original message.

The system must never silently create inaccurate customer or order information.

## 7.4. Processing Without AI

The first version should use straightforward rule-based processing.

Use:
- Keyword detection.
- Regular expressions.
- Basic text normalization.
- Pydantic validation.

Keep the message-processing logic modular so that an AI-based extraction provider can be added later.

AI integration is not required for version 1.0.

---

# 8. Response Timer

Track how long each request has been waiting for a response.

Display:

- Time since request creation.
- Time since the last customer message.
- Time since the last business reply.
- Whether the response deadline has been exceeded.

Allow the user to configure a default response target, for example 24 hours.

Important:

Calculate response time based on actual message timestamps, not application startup time.

Provide visual indicators:

- Normal — within target.
- Warning — approaching deadline.
- Overdue — deadline exceeded.

Do not automatically change request statuses based on timers.

---

# 9. Automation Rules

Create a simple rule-based automation system.

Users should be able to define conditions and corresponding suggested actions.

Examples:

**Rule 1: Overdue Request**

Condition:
Request has been waiting for a response for more than 24 hours.

Action:
Display an attention notification.

**Rule 2: New Telegram Request**

Condition:
A new Telegram message is received.

Action:
Create a processing suggestion.

**Rule 3: Possible Cancellation**

Condition:
Incoming message contains cancellation-related keywords.

Action:
Suggest changing the request status to CANCELLED.

All important actions must require user confirmation.

Automation rules should be stored in the database.

Do not implement a complicated visual workflow editor in version 1.0.

A simple rule management interface is sufficient.

---

# 10. Integrations

## 10.1. Telegram Bot Integration

Telegram is the first external integration.

Requirements:

- Connect using a Telegram Bot Token.
- Verify connection.
- Receive incoming messages.
- Store message text and metadata.
- Identify customers using Telegram user IDs.
- Support text messages.
- Support outgoing replies.
- Handle API errors.
- Display connection status.

Use Telegram long polling for the initial local desktop version.

The Telegram integration must run in a background worker so that it never freezes the graphical interface.

Do not expose the bot token in logs, UI screenshots or source code.

Do not attempt to read private Telegram conversations that the bot does not have access to.

## 10.2. Gmail Integration

Implement after Telegram is stable.

Requirements:

- Connect through Google OAuth 2.0.
- Read incoming emails from an authorized Gmail account.
- Extract sender, subject, body and timestamp.
- Create message records.
- Link messages to customers.
- Support sending replies after user confirmation.
- Handle expired authentication tokens.

Use the official Gmail API.

Store OAuth credentials securely using the operating system credential manager where possible.

Do not store passwords or tokens directly in the SQLite database.

## 10.3. Website Integration (Future)

Allow an external website to submit requests through an API.

Possible future endpoint:

POST /api/v1/requests

The endpoint should validate incoming data and create a request.

This feature is not required for the initial desktop release.

---

# 11. Database Design

Use SQLite with SQLAlchemy.

Implement the following entities.

## 11.1. Customers

Fields:

- id — UUID, primary key.
- full_name — string.
- email — nullable string.
- telegram_user_id — nullable string.
- telegram_username — nullable string.
- phone — nullable string.
- notes — nullable text.
- created_at — datetime.
- updated_at — datetime.

## 11.2. Requests

Fields:

- id — UUID, primary key.
- request_number — unique integer.
- customer_id — foreign key.
- title — string.
- description — nullable text.
- request_type — enum.
- status — enum.
- priority — enum.
- source_channel — enum.
- created_at — datetime.
- updated_at — datetime.
- completed_at — nullable datetime.
- assigned_to — nullable string.

## 11.3. Messages

Fields:

- id — UUID, primary key.
- customer_id — foreign key.
- request_id — nullable foreign key.
- channel — enum.
- external_message_id — nullable string.
- direction — INCOMING / OUTGOING.
- subject — nullable string.
- content — text.
- received_at — datetime.
- created_at — datetime.
- delivery_status — nullable enum.

External message IDs should be unique within their corresponding channel to prevent duplicate imports.

## 11.4. Order Details

Fields:

- id — UUID, primary key.
- request_id — foreign key.
- product_name — string.
- quantity — integer.
- unit_price — nullable decimal.
- currency — nullable string.
- attributes — nullable JSON.

## 11.5. Internal Notes

Fields:

- id — UUID, primary key.
- request_id — foreign key.
- content — text.
- created_at — datetime.

## 11.6. Activity Logs

Fields:

- id — UUID, primary key.
- request_id — nullable foreign key.
- customer_id — nullable foreign key.
- action — string.
- description — text.
- created_at — datetime.

Record important actions:
- Request created.
- Request status changed.
- Customer updated.
- Message sent.
- Request completed.
- Request cancelled.

## 11.7. Automation Rules

Fields:

- id — UUID, primary key.
- name — string.
- description — nullable text.
- enabled — boolean.
- trigger_type — string.
- conditions — JSON.
- action_type — string.
- action_parameters — JSON.
- created_at — datetime.

## 11.8. Application Settings

Store non-sensitive configuration such as:

- Theme.
- Language.
- Response deadline.
- Notification preferences.
- UI preferences.

Sensitive credentials must be stored separately.

---

# 12. UI / UX Requirements

## 12.1. Visual Direction

Create a modern, creative and professional desktop interface.

The application should look like a polished commercial SaaS product.

Avoid generic default Qt styling.

Design characteristics:

- Dark theme.
- Clean typography.
- Consistent spacing.
- Subtle borders.
- Rounded cards.
- Minimal animations.
- Clear visual hierarchy.
- Functional status indicators.

Suggested color palette:

Background: #141313

Secondary Background: #242322

Primary Accent: #90C6A7

Secondary Accent: #3D646A

Warning: #D6A85F

Danger: #C96C73

Primary Text: #E2E1E4

Secondary Text: #A49FB8

Use the Press Start 2P font sparingly, if at all. The main interface should prioritize readability over pixel aesthetics.

## 12.2. Main Window

Layout:

- Fixed sidebar.
- Top navigation bar.
- Main content area.
- Optional notification area.

The window should be resizable.

Recommended minimum size: 1100 × 700 pixels.

## 12.3. Interaction Requirements

- All buttons must have functional actions.
- Forms must validate input.
- Loading indicators must be displayed during long operations.
- Errors must be communicated clearly.
- Confirm destructive actions.
- Provide empty states when no data exists.
- Support keyboard navigation where practical.

Never use placeholder buttons that appear functional but do nothing.

---

# 13. Application Architecture and Folder Structure

Use the following structure:

FlowDesk/
│
├── src/
│   └── flowdesk/
│       ├── main.py
│       │
│       ├── core/
│       │   ├── config.py
│       │   ├── logging.py
│       │   └── exceptions.py
│       │
│       ├── domain/
│       │   ├── enums.py
│       │   └── entities.py
│       │
│       ├── database/
│       │   ├── connection.py
│       │   ├── models.py
│       │   └── repositories/
│       │
│       ├── application/
│       │   ├── services/
│       │   └── use_cases/
│       │
│       ├── integrations/
│       │   ├── base.py
│       │   ├── telegram/
│       │   └── gmail/
│       │
│       ├── processing/
│       │   ├── parser.py
│       │   ├── extractor.py
│       │   └── duplicate_detection.py
│       │
│       ├── automation/
│       │   ├── engine.py
│       │   └── rules.py
│       │
│       ├── workers/
│       │   └── background_worker.py
│       │
│       └── ui/
│           ├── main_window.py
│           ├── components/
│           ├── pages/
│           │   ├── dashboard.py
│           │   ├── inbox.py
│           │   ├── orders.py
│           │   ├── customers.py
│           │   ├── automation.py
│           │   ├── integrations.py
│           │   └── settings.py
│           ├── dialogs/
│           └── styles/
│
├── tests/
│   ├── unit/
│   ├── integration/
│   └── ui/
│
├── migrations/
├── assets/
├── docs/
├── .env.example
├── .gitignore
├── requirements.txt
├── pyproject.toml
└── README.md

You may adjust the structure when necessary, but keep responsibilities separated.

---

# 14. Error Handling and Reliability

The application must handle:

- Telegram connection failures.
- Gmail authentication errors.
- Network interruptions.
- Database errors.
- Invalid incoming messages.
- Duplicate messages.
- Failed outgoing messages.
- Invalid user input.

Requirements:

1. The desktop application must not crash because of an external API failure.
2. Failed messages must not disappear.
3. Failed outgoing messages must be identifiable and retryable.
4. Database transactions must be used for important operations.
5. Logs must contain useful debugging information.
6. Sensitive credentials must never be written to logs.

Use Python's standard logging module.

Display understandable error messages to users instead of raw Python tracebacks.

---

# 15. Security and Privacy

- Never hardcode API tokens.
- Never commit credentials to GitHub.
- Use keyring for sensitive credentials.
- Validate incoming external data.
- Use parameterized database queries through SQLAlchemy.
- Do not execute code received in messages.
- Do not expose customer information unnecessarily.
- Provide a way to delete customer records and associated data.
- Do not store payment card information.

Create a proper .gitignore file.

---

# 16. Testing Requirements

Use pytest.

Minimum test coverage should include:

**Unit Tests**
- Customer creation.
- Request creation.
- Status changes.
- Message parsing.
- Duplicate detection.
- Response timer calculations.

**Integration Tests**
- Database persistence.
- Telegram message processing.
- Request creation from incoming messages.
- Failed outgoing message handling.

**UI Tests**
- Main navigation.
- Creating a request.
- Editing a request.
- Changing request status.
- Form validation.

External API tests must use mocks or test fixtures where possible.

Do not require real Telegram or Gmail credentials to run the automated test suite.

---

# 17. Development Roadmap

Development must happen in phases.

Do not attempt to implement everything at once.

## Phase 1 — Project Foundation

Tasks:
- Create Python project.
- Set up virtual environment.
- Configure dependencies.
- Create application entry point.
- Create main window.
- Implement sidebar navigation.
- Implement dark theme.
- Configure logging.

Deliverable: A working desktop application with navigation.

## Phase 2 — Database and Core Logic

Tasks:
- Configure SQLAlchemy.
- Create database models.
- Configure SQLite.
- Add migrations.
- Implement repositories.
- Implement customer management.
- Implement request management.
- Implement message storage.
- Add activity history.

Deliverable: A working local CRM without external integrations.

## Phase 3 — Main UI

Tasks:
- Implement Dashboard.
- Implement Inbox.
- Implement Orders table.
- Implement Kanban view.
- Implement Customer profiles.
- Implement request details dialog.
- Add filtering and searching.
- Add form validation.

Deliverable: A functional application that can manage manually created requests.

## Phase 4 — Telegram Integration

Tasks:
- Configure Telegram Bot API.
- Implement background polling.
- Receive incoming messages.
- Identify customers.
- Prevent duplicate imports.
- Store messages.
- Create processing suggestions.
- Implement outgoing replies.
- Handle connection errors.

Deliverable: FlowDesk can receive and send Telegram messages.

## Phase 5 — Message Processing

Tasks:
- Implement rule-based message parser.
- Extract customer information.
- Extract products and quantities.
- Suggest request types.
- Implement confirmation dialog.
- Implement duplicate detection.
- Add request review workflow.

Deliverable: Incoming messages can be converted into structured requests.

## Phase 6 — Automation

Tasks:
- Implement response timer.
- Implement overdue notifications.
- Create automation rules.
- Add cancellation detection.
- Add configurable response deadlines.

Deliverable: Basic semi-automatic business workflow.

## Phase 7 — Gmail Integration

Tasks:
- Configure Google Cloud project.
- Configure Gmail API.
- Implement OAuth authentication.
- Receive incoming emails.
- Extract sender and message content.
- Implement customer matching.
- Support sending replies.
- Handle authentication errors.

Deliverable: Telegram and Gmail messages are available in one Inbox.

## Phase 8 — Finalization

Tasks:
- Complete automated tests.
- Fix bugs.
- Improve UI consistency.
- Add application settings.
- Add README documentation.
- Add screenshots.
- Prepare Windows executable using PyInstaller.
- Verify installation and startup on a clean environment.

Deliverable: Version 1.0 release.

---

# 18. Definition of Done

The first complete release is considered successful when:

1. FlowDesk starts as a Windows desktop application.
2. Users can create and manage customers.
3. Users can create and manage requests.
4. Users can change request statuses.
5. Incoming Telegram messages are saved automatically.
6. Messages can be converted into structured requests.
7. Users can review and confirm extracted information.
8. Users can reply through Telegram.
9. Response timers work correctly.
10. Activity history is preserved.
11. The application handles network interruptions.
12. The project has automated tests.
13. The project has complete setup documentation.
14. No credentials are exposed in the repository.

Gmail integration is an additional release milestone after the Telegram-based version is stable.

---

# 19. Cursor Development Instructions

These instructions are mandatory throughout development.

## General Rules

1. Follow this specification as the primary project reference.
2. Do not generate the entire application in one response.
3. Work incrementally, implementing one development phase at a time.
4. Before modifying files, inspect the existing project structure.
5. Do not overwrite existing working functionality without a clear reason.
6. Keep the code modular and readable.
7. Use type hints wherever practical.
8. Follow PEP 8.
9. Add docstrings to important classes and public methods.
10. Handle errors explicitly.
11. Write tests for important business logic.
12. Never invent external API behavior.
13. Use official API documentation when implementing integrations.

## AI-Assisted Development Workflow

For every significant feature:

1. Explain what needs to be implemented.
2. Identify the relevant files.
3. Explain the proposed implementation.
4. Implement the feature.
5. Run relevant tests.
6. Check for regressions.
7. Explain how the implementation works.
8. Summarize changed files and remaining issues.

Do not proceed to the next major phase if the current phase has unresolved critical errors.

## Important Learning Requirement

The developer is still learning programming.

Therefore:
- Explain architectural decisions in understandable language.
- Explain unfamiliar programming concepts.
- Do not hide important logic behind unnecessary abstractions.
- Avoid overly complicated implementations.
- Prefer understandable code over clever code.
- When fixing errors, explain their causes.
- Do not silently remove functionality to make tests pass.

The objective is not only to produce working software but also to understand how it works.

## Initial Task

Start with Phase 1 only.

First:
1. Inspect the development environment.
2. Check Python and pip availability.
3. Create the project structure.
4. Set up the virtual environment.
5. Install the required Phase 1 dependencies.
6. Create the main application entry point.
7. Implement the main window and navigation sidebar.
8. Implement the initial dark theme.

Do not implement database functionality, Telegram integration, Gmail integration or automation yet.

When Phase 1 is complete:
- Run the application.
- Verify navigation.
- Check for errors.
- Explain the project structure.
- Wait for approval before starting Phase 2.

---

# 20. GitHub Repository Requirements

Repository name: flowdesk

Suggested description:

"FlowDesk is a desktop-based business management application that centralizes customer inquiries, processes incoming messages and helps small businesses manage orders through semi-automated workflows."

Repository should contain:

- Professional README.md.
- Project description.
- Feature list.
- Technology stack.
- Screenshots.
- Installation instructions.
- Architecture overview.
- Roadmap.
- License.

Do not publish API credentials, personal customer data or real message contents.

Use synthetic demo data for screenshots.

---

**END OF SPECIFICATION**