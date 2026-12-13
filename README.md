# FlowDesk

FlowDesk is a Windows desktop application for collecting and organizing customer inquiries. This repository currently contains **Phase 1**: a window you can open, a sidebar you can navigate, a dark theme, and logging.

Later phases add the database, inbox, orders, Telegram, and email. Those features are not in the app yet.

## Requirements

- Windows
- Python 3.12 or newer (3.14 is what this project was set up with)
- The `py` launcher, which comes with the official Python installer

## Run the app

From the project folder:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip install -e .
.\.venv\Scripts\python.exe -m flowdesk
```

`pip install -e .` installs FlowDesk in editable mode. Python reads the code in `src/` directly, so later edits apply the next time you start the app.

In Cursor, choose the interpreter at `.venv\Scripts\python.exe`. The editor may otherwise use a different Python that does not have PySide6 installed. The workspace setting in `.vscode/settings.json` points at this environment.

You can also start it with:

```powershell
.\.venv\Scripts\flowdesk.exe
```

## Logs

Startup and navigation are written to a log file:

`%LOCALAPPDATA%\FlowDesk\logs\flowdesk.log`

The same lines are printed in the terminal. Passwords and API tokens are not logged. Phase 1 does not ask for any credentials.

## Project layout

```text
src/flowdesk/
  main.py                 starts the application
  core/config.py          names, window size, colors, log folder
  core/logging.py         configures the log file and terminal output
  ui/main_window.py       the window layout
  ui/components/sidebar.py
  ui/pages/section_page.py
  ui/styles/theme.qss     colors and spacing
```
