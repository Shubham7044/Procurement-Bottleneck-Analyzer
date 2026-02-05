import pandas as pd
from src.db import engine

query = """
SELECT supplier,
       AVG(julianday(end_time) - julianday(start_time)) AS avg_delay
FROM procurement_events
WHERE step = 'Vendor'
GROUP BY supplier
ORDER BY avg_delay DESC;
"""

df = pd.read_sql(query, engine)
print("\n📌 Supplier Delay Risk:")
print(df)

risky = df.iloc[0]
print(f"\n⚠️ High-Risk Supplier: {risky['supplier']} with {round(risky['avg_delay'],2)} days average delay")
