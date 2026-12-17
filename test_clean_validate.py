import pandas as pd
from clean_validate import clean_claims, run_quality_checks


def sample_claims():
    return pd.DataFrame({
        "claim_id": ["C1", "C1", "C2", "C3", "C4"],
        "member_id": ["M1"] * 5,
        "provider_id": ["P1"] * 5,
        "service_date": ["2024-01-10", "2024-01-10", "2024-02-10", "2024-13-99", "2024-03-10"],
        "claim_amount": [100.0, 100.0, -5.0, 50.0, None],
        "diagnosis_code": ["I10"] * 5,
        "status": ["PAID"] * 5,
    })


def test_duplicates_removed():
    cleaned = clean_claims(sample_claims())
    assert cleaned["claim_id"].is_unique


def test_invalid_rows_removed():
    cleaned = clean_claims(sample_claims())
    assert list(cleaned["claim_id"]) == ["C1"]


def test_quality_checks_count_issues():
    report = run_quality_checks(sample_claims())
    assert report["duplicate_claim_ids"] == 1
    assert report["negative_claim_amount"] == 1
    assert report["missing_claim_amount"] == 1
    assert report["invalid_service_date"] == 1