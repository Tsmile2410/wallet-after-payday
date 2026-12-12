"""Repository root entrypoint compatible with `python3 -P -s main.py`."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from action_module import run


if __name__ == "__main__":
    raise SystemExit(run())
