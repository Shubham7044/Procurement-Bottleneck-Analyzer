import pandas as pd
from src.db import engine

df = pd.read_csv("data/raw/procurement_events.csv")
df.to_sql("procurement_events", engine, if_exists="replace", index=False)
print("✅ Data loaded into database")
