"""Load `.env` from the repository root and expose shared settings."""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

_REPO_ROOT = Path(__file__).resolve().parent
load_dotenv(_REPO_ROOT / ".env")

DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "llama3.1")
