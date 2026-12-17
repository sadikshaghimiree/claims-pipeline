import sqlite3
import pandas as pd

sql = open("queries.sql").read()

with sqlite3.connect("claims.db") as conn:
    for i, query in enumerate([q for q in sql.split(";") if q.strip()], 1):
        print(f"\n--- Query {i} ---")
        print(pd.read_sql_query(query, conn).head(8).to_string(index=False))