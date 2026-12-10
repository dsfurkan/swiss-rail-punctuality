"""Project-wide paths and constants."""

from pathlib import Path

# This file lives in: <project>/src/swiss_rail_punctuality/config.py
# parents[0] = swiss_rail_punctuality/, parents[1] = src/, parents[2] = project root
PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "data"
RAW_DIR = DATA_DIR / "raw"

CKAN_URL = "https://api.opentransportdata.swiss/ckan-api/package_show"
DATASET_ID = "ist-daten-v2"
