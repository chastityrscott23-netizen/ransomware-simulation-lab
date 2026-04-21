"""Safely simulate ransomware-style file impact without encryption or malware."""

from __future__ import annotations

import logging
from pathlib import Path

from utils import (
    LAB_DIR,
    MANIFEST_FILE,
    MOCK_EXTENSION,
    RANSOM_NOTE_FILE,
    ensure_lab_directory,
    setup_logging,
    timestamp_utc,
    write_json,
)

SKIP_FILENAMES = {
    MANIFEST_FILE.name,
    RANSOM_NOTE_FILE.name,
    "ransomware_simulation.log",
}

RANSOM_NOTE_TEXT = """Your files have been locked.

This is a SAFE internal training simulation.
No encryption has occurred.

Recommended response:
1. Isolate the affected host
2. Review logs
3. Validate scope
4. Restore files using the recovery process
"""



def get_target_files(target_dir: Path) -> list[Path]:
    """Return files eligible for safe renaming simulation."""
    targets: list[Path] = []
    for path in target_dir.iterdir():
        if not path.is_file():
            continue
        if path.name in SKIP_FILENAMES:
            continue
        if path.suffix == MOCK_EXTENSION:
            continue
        targets.append(path)
    return targets



def simulate_file_impact(targets: list[Path]) -> dict:
    """Rename files with a harmless extension and build a manifest."""
    manifest = {
        "simulation_time_utc": timestamp_utc(),
        "extension_used": MOCK_EXTENSION,
        "files": [],
    }

    for original_path in targets:
        new_path = original_path.with_name(original_path.name + MOCK_EXTENSION)
        original_path.rename(new_path)
        manifest["files"].append(
            {
                "original_name": original_path.name,
                "simulated_name": new_path.name,
            }
        )
        logging.warning("Simulated impact on file: %s -> %s", original_path.name, new_path.name)

    return manifest



def write_ransom_note() -> None:
    """Write a harmless mock ransom note."""
    RANSOM_NOTE_FILE.write_text(RANSOM_NOTE_TEXT, encoding="utf-8")
    logging.warning("Created mock ransom note: %s", RANSOM_NOTE_FILE.name)


if __name__ == "__main__":
    ensure_lab_directory()
    setup_logging()
    logging.info("Starting safe ransomware simulation in: %s", LAB_DIR)

    target_files = get_target_files(LAB_DIR)
    if not target_files:
        logging.error("No eligible files found. Run create_lab_files.py first.")
        raise SystemExit(1)

    manifest = simulate_file_impact(target_files)
    write_json(MANIFEST_FILE, manifest)
    logging.info("Wrote manifest: %s", MANIFEST_FILE.name)

    write_ransom_note()
    logging.info("Simulation complete. Review the lab directory and logs.")
