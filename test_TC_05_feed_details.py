import pytest

def test_feed_details_status_flag():
    # Simulate checking AA_DMSI_FEED_DETAILS status flags
    records = [
        {"feed_to_s0": "Y", "s0_to_s1": "Y", "s1_to_s2": "Y"},
        {"feed_to_s0": "Y", "s0_to_s1": "Y", "s1_to_s2": "N"},
    ]
    assert all(
        r["feed_to_s0"] == "Y" and r["s0_to_s1"] == "Y" and r["s1_to_s2"] == "Y" for r in records
    )
