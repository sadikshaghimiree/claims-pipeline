import sqlite3
import pandas as pd



def run_quality_checks(claims):
    dates = pd.to_datetime(claims["service_date"], errors="coerce")
    return {
        "total_rows": len(claims),
        "duplicate_claim_ids": int(claims.duplicated(subset="claim_id").sum()),
        "missing_claim_amount": int(claims["claim_amount"].isna().sum()),
        "negative_claim_amount": int((claims["claim_amount"] < 0).sum()),
        "missing_diagnosis_code": int(claims["diagnosis_code"].isna().sum()),
        "invalid_service_date": int(dates.isna().sum()),
    }

def clean_claims(claims):
    df = claims.drop_duplicates(subset="claim_id").copy()
    df["service_date"] = pd.to_datetime(df["service_date"], errors="coerce")
    df = df.dropna(subset=["claim_amount", "diagnosis_code", "service_date"])
    df = df[df["claim_amount"] > 0]
    return df.reset_index(drop=True)

def main():
    claims = pd.read_csv("claims.csv")
    elig = pd.read_csv("eligibility.csv")
    print("=== Data quality report (raw data) ===")
    report = run_quality_checks(claims)
    for check, count in report.items():
        print(f"{check:25s} {count}")

    cleaned = clean_claims(claims)
    print(f"\nRows before cleaning: {len(claims)}")
    print(f"Rows after cleaning:  {len(cleaned)}")
    print(f"Rows removed:         {len(claims) - len(cleaned)}")

    print(run_quality_checks(cleaned))

    cleaned["service_date"] = cleaned["service_date"].dt.strftime("%Y-%m-%d")

    with sqlite3.connect("claims.db") as conn:
        cleaned.to_sql("claims_clean", conn, if_exists="replace", index=False)
        elig.to_sql("eligibility", conn, if_exists="replace", index=False)

    print("Saved claims_clean and eligibility to claims.db")

if __name__ == "__main__":
    main()


