import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

steps = ["Requisition", "Approval", "PO Creation", "Vendor", "Delivery", "Payment"]
suppliers = ["Supplier_A", "Supplier_B", "Supplier_C"]

rows = []
for i in range(500):
    request_id = f"REQ_{i}"
    start = datetime.now() - timedelta(days=random.randint(1, 30))

    for step in steps:
        duration = random.randint(1, 5)
        if step == "Approval":
            duration += random.randint(2, 5)  # approvals delayed
        if step == "Vendor" and random.random() < 0.3:
            duration += random.randint(3, 6)  # supplier delays

        end = start + timedelta(days=duration)

        rows.append([
            request_id,
            step,
            random.choice(suppliers),
            start,
            end,
            "Completed"
        ])
        start = end

df = pd.DataFrame(rows, columns=["request_id", "step", "supplier", "start_time", "end_time", "status"])
df.to_csv("data/raw/procurement_events.csv", index=False)
print("✅ Sample procurement data generated")
