import sqlite3
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

def query(name):
    with sqlite3.connect(ROOT / "data" / "growth.db") as con:
        return pd.read_sql((ROOT / "sql" / f"{name}.sql").read_text(), con)
