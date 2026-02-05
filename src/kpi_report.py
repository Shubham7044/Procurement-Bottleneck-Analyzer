import pandas as pd
from src.db import engine

query = """
SELECT
    COUNT(DISTINCT request_id) AS total_requests,
    AVG(julianday(end_time) - julianday(start_time)) AS avg_step_time
FROM procurement_events;
"""

df = pd.read_sql(query, engine)
print("\n📊 Procurement KPIs:")
print(df)
