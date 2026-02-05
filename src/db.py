from sqlalchemy import create_engine

DB_URL = "sqlite:///procurement.db"  # simple local DB
engine = create_engine(DB_URL)
