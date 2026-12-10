"""Download the latest daily Ist-Daten file from opentransportdata.swiss."""

import os
from pathlib import Path

import requests
from dotenv import load_dotenv

from swiss_rail_punctuality.config import CKAN_URL, DATASET_ID, PROJECT_ROOT, RAW_DIR


def list_daily_files(api_key: str) -> list[dict]:
    """Return name, download URL and size of every daily Ist-Daten file."""
    response = requests.get(
        CKAN_URL,
        params={"id": DATASET_ID},
        headers={"Authorization": f"Bearer {api_key}"},
        timeout=30,
    )
    response.raise_for_status()  # if there is an error like 403, 404, stop here

    files = []
    for r in response.json()["result"]["resources"]:
        files.append(
            {
                "file_name": r["identifier"],
                "url": r["url"],
                "size_bytes": r["byte_size"],
            }
        )
    return files


def get_latest_file(files: list[dict]) -> dict:
    """Return the file with the most recent date (file names start with YYYY-MM-DD)."""
    latest_name = max(f["file_name"] for f in files)
    return next(f for f in files if f["file_name"] == latest_name)


def download_file(file: dict, target_dir: Path) -> Path:
    """Download one daily file into target_dir and verify its size."""
    target_dir.mkdir(parents=True, exist_ok=True)
    target_path = target_dir / file["file_name"]
    expected_size = file["size_bytes"]

    # Skip only if the file exists AND is complete
    if target_path.exists() and target_path.stat().st_size == expected_size:
        print(f"Already downloaded: {target_path.name}")
        return target_path

    # Otherwise (missing or incomplete): download and overwrite
    with requests.get(file["url"], stream=True, timeout=60) as response:
        response.raise_for_status()
        with open(target_path, "wb") as f:
            f.writelines(response.iter_content(chunk_size=1024 * 1024))

    # Verify the download
    actual_size = target_path.stat().st_size
    if actual_size != expected_size:
        raise ValueError(
            f"Incomplete download for {target_path.name}: "
            f"expected {expected_size} bytes, got {actual_size}"
        )

    return target_path


def main() -> None:
    """Run the ingest step: find the latest file and download it."""
    load_dotenv(PROJECT_ROOT / ".env")
    api_key = os.environ.get("OTD_API_KEY")
    if not api_key:
        raise RuntimeError("OTD_API_KEY is not set. Add it to .env or the environment.")

    files = list_daily_files(api_key)
    latest = get_latest_file(files)
    path = download_file(latest, RAW_DIR)
    print(f"Latest file ready: {path}")


if __name__ == "__main__":
    main()
