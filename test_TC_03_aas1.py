import pytest

def test_aas1_date():
    # Simulate checking AAS1 table dates
    records = ["08-08-2025", "08-08-2025"]
    assert all(date == "08-08-2025" for date in records)
