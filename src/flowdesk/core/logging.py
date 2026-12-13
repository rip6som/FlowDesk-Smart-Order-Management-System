"""Configure Python's built-in logging for FlowDesk.

The file is named logging.py because that is the project layout in the
specification. Inside this package the module is flowdesk.core.logging, so
`import logging` below still means Python's standard logging library.
"""

from __future__ import annotations

import logging
import sys
from pathlib import Path

from flowdesk.core.config import log_directory

LOG_FORMAT = "%(asctime)s %(levelname)s [%(name)s] %(message)s"
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"


def setup_logging() -> Path:
    """Send logs to the terminal and to a file. Return the log file path.

    Calling this twice does not add a second copy of every message.
    """
    log_dir = log_directory()
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = log_dir / "flowdesk.log"

    root_logger = logging.getLogger()
    root_logger.setLevel(logging.INFO)
    if root_logger.handlers:
        return log_file

    formatter = logging.Formatter(LOG_FORMAT, datefmt=DATE_FORMAT)

    file_handler = logging.FileHandler(log_file, encoding="utf-8")
    file_handler.setFormatter(formatter)

    # stderr stays readable in the terminal that launched the app.
    stream_handler = logging.StreamHandler(sys.stderr)
    stream_handler.setFormatter(formatter)

    root_logger.addHandler(file_handler)
    root_logger.addHandler(stream_handler)
    return log_file
