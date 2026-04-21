"""Restore files renamed during the safe ransomware simulation."""

from __future__ import annotations

import logging
from pathlib import Path

from utils import LAB_DIR, MANIFEST_FILE, ensure_lab_directory, read_json, setup_logging



def restore_files() -> None:
    """Restore original file names using the manifest file."""
    if not MANIFEST_FILE.exists():
        logging.error("Manifest not found: %s", MANIFEST_FILE)
        raise SystemExit(1)

    manifest = read_json(MANIFEST_FILE)
    file_entries = manifest.get("files", [])
    if not file_entries:
        logging.error("Manifest exists but contains no file entries.")
        raise SystemExit(1)

    for entry in file_entries:
        simulated_path = LAB_DIR / entry["simulated_name"]
        original_path = LAB_DIR / entry["original_name"]

        if not simulated_path.exists():
            logging.warning("Skipping missing file: %s", simulated_path.name)
            continue

        simulated_path.rename(original_path)
        logging.info("Restored file: %s -> %s", simulated_path.name, original_path.name)


if __name__ == "__main__":
    ensure_lab_directory()
    setup_logging()
    logging.info("Starting restore process in: %s", LAB_DIR)
    restore_files()
    logging.info("Restore complete.")
