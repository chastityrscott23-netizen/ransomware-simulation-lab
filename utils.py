"""Utility functions for the ransomware simulation lab."""

from __future__ import annotations

import json
import logging
from datetime import datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
LAB_DIR = PROJECT_ROOT / "lab_environment"
LOG_FILE = LAB_DIR / "ransomware_simulation.log"
MANIFEST_FILE = LAB_DIR / "attack_manifest.json"
RANSOM_NOTE_FILE = LAB_DIR / "README_RESTORE_FILES.txt"
MOCK_EXTENSION = ".locked"


def ensure_lab_directory() -> Path:
    """Create the lab directory if it does not already exist."""
    LAB_DIR.mkdir(parents=True, exist_ok=True)
    return LAB_DIR


def setup_logging() -> None:
    """Configure file and console logging."""
    ensure_lab_directory()

    logger = logging.getLogger()
    logger.setLevel(logging.INFO)

    if logger.handlers:
        logger.handlers.clear()

    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")

    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)



def write_json(path: Path, data: dict) -> None:
    """Write JSON data to disk."""
    with path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)



def read_json(path: Path) -> dict:
    """Read JSON data from disk."""
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)



def timestamp_utc() -> str:
    """Return a UTC timestamp string."""
    return datetime.utcnow().isoformat() + "Z"
