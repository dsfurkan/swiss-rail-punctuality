from swiss_rail_punctuality.ingest import get_latest_file


def test_get_latest_file_returns_most_recent_date():
    # Arrange: fake list, deliberately NOT sorted by date
    files = [
        {"file_name": "2026-11-30_IstDaten.csv", "url": "a", "size_bytes": 1},
        {"file_name": "2026-12-08_IstDaten.csv", "url": "b", "size_bytes": 2},
        {"file_name": "2026-12-01_IstDaten.csv", "url": "c", "size_bytes": 3},
    ]

    # Act: call the function
    latest = get_latest_file(files)

    # Assert: check the result
    assert latest["file_name"] == "2026-12-08_IstDaten.csv"


def test_get_latest_file_single_file():
    # Arrange: fake list with only one file
    files = [
        {"file_name": "2026-12-08_IstDaten.csv", "url": "b", "size_bytes": 2},
    ]

    # Act: call the function
    latest = get_latest_file(files)

    # Assert: check the result
    assert latest["file_name"] == "2026-12-08_IstDaten.csv"
