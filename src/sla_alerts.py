import pandas as pd
from src.db import engine

APPROVAL_SLA_DAYS = 5
VENDOR_SLA_DAYS = 4

def check_sla_breaches():
    query = """
    SELECT step,
           AVG(julianday(end_time) - julianday(start_time)) AS avg_days
    FROM procurement_events
    GROUP BY step;
    """

    df = pd.read_sql(query, engine)

    breaches = []

    for _, row in df.iterrows():
        step = row["step"]
        avg_days = row["avg_days"]

        if step == "Approval" and avg_days > APPROVAL_SLA_DAYS:
            breaches.append(f"🚨 SLA BREACH: Approval avg {round(avg_days,2)} days (SLA {APPROVAL_SLA_DAYS} days)")

        if step == "Vendor" and avg_days > VENDOR_SLA_DAYS:
            breaches.append(f"🚨 SLA BREACH: Vendor avg {round(avg_days,2)} days (SLA {VENDOR_SLA_DAYS} days)")

    if breaches:
        print("\n".join(breaches))
    else:
        print("✅ No SLA breaches detected.")

if __name__ == "__main__":
    check_sla_breaches()
