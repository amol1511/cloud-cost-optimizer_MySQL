import os
import pandas as pd
from sqlalchemy import create_engine

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL, pool_pre_ping=True)

def get_cloud_costs():
    query = "SELECT * FROM cloud_costs"
    try:
        return pd.read_sql(query, engine)
    except Exception as e:
        print(e)
        return pd.DataFrame()

def get_recommendations():
    query = "SELECT * FROM ai_recommendations"
    try:
        return pd.read_sql(query, engine)
    except Exception as e:
        print(e)
        return pd.DataFrame()
