import random
from datetime import date, timedelta
import pandas as pd

random.seed(42)

N_MEMBERS = 200
N_CLAIMS = 1000

def random_date(start, end):
    days_between = (end - start).days
    return start + timedelta(days=random.randint(0, days_between))

members = []
for m in range(1, N_MEMBERS + 1):
    start = random_date(date(2023, 1, 1), date(2024, 6, 30))
    end = start + timedelta(days=random.randint(180, 730))
    members.append({
        "member_id": f"M{m:04d}",
        "coverage_start": start,
        "coverage_end": end,
    })

eligibility = pd.DataFrame(members)
eligibility.to_csv("eligibility.csv", index=False)
print(eligibility.head())

DIAGNOSES = ["E11.9", "I10", "J45.909", "M54.5", "K21.9", "F41.1"]
STATUSES = ["PAID", "DENIED", "PENDING"]

claims_list = []
for c in range(1, N_CLAIMS + 1):
    claims_list.append({
        "claim_id": f"C{c:05d}",
        "member_id": f"M{random.randint(1, N_MEMBERS):04d}",
        "provider_id": f"P{random.randint(1, 30):03d}",
        "service_date": random_date(date(2023, 1, 1), date(2025, 6, 30)),
        "claim_amount": round(random.uniform(20, 5000), 2),
        "diagnosis_code": random.choice(DIAGNOSES),
        "status": random.choice(STATUSES),
    })

claims = pd.DataFrame(claims_list)
print(claims.head())

claims.loc[random.sample(range(N_CLAIMS), 30), "claim_amount"] = None
claims.loc[random.sample(range(N_CLAIMS), 15), "claim_amount"] = -100.0
claims.loc[random.sample(range(N_CLAIMS), 20), "diagnosis_code"] = None

claims = pd.concat([claims, claims.sample(25, random_state=1)], ignore_index=True)

claims["service_date"] = claims["service_date"].astype(str)
bad_rows = random.sample(range(len(claims)), 10)
claims.loc[bad_rows, "service_date"] = "2025-13-45"

claims.to_csv("claims.csv", index=False)
print("Rows in claims.csv:", len(claims))
print(claims.isna().sum())