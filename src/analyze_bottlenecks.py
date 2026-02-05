import pandas as pd
from src.db import engine

query = """
SELECT step,
       AVG(julianday(end_time) - julianday(start_time)) AS avg_days
FROM procurement_events
GROUP BY step
ORDER BY avg_days DESC;
"""

df = pd.read_sql(query, engine)

print("\n📌 Average Time per Procurement Step:")
print(df)

bottleneck = df.iloc[0]
print(f"\n🚨 Bottleneck Identified: {bottleneck['step']} taking {round(bottleneck['avg_days'],2)} days on average")