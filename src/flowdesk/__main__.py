"""Start the app with `python -m flowdesk`.

Python only does that when a package contains __main__.py.
`main.py` holds the startup function. This file calls it.
"""

from flowdesk.main import main

if __name__ == "__main__":
    raise SystemExit(main())
