"""Create safe dummy files for the ransomware simulation lab."""

from __future__ import annotations

from pathlib import Path

from utils import LAB_DIR, ensure_lab_directory, setup_logging
import logging


SAMPLE_FILES = {
    "Finance_Q1_Report.txt": "Quarterly finance report placeholder data.\n",
    "HR_Payroll_Summary.txt": "Payroll summary placeholder data.\n",
    "Operations_Vendor_List.txt": "Vendor list placeholder data.\n",
    "Security_Awareness_Notes.txt": "Security awareness notes placeholder data.\n",
    "IT_Asset_Inventory.txt": "IT asset inventory placeholder data.\n",
}



def create_files(target_dir: Path) -> None:
    """Create sample business files for the lab."""
    for filename, content in SAMPLE_FILES.items():
        path = target_dir / filename
        path.write_text(content, encoding="utf-8")
        logging.info("Created sample file: %s", path.name)


if __name__ == "__main__":
    ensure_lab_directory()
    setup_logging()
    logging.info("Creating lab files in: %s", LAB_DIR)
    create_files(LAB_DIR)
    logging.info("Lab setup complete.")
