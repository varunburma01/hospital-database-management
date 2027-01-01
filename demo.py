"""Query the in-memory, entirely fictional sample database."""
import sqlite3
from pathlib import Path
root = Path(__file__).resolve().parent
with sqlite3.connect(":memory:") as db:
    for name in ("schema.sql", "sample.sql"):
        db.executescript((root / name).read_text())
    for table in ("department", "staff", "patient", "appointment", "medication", "prescription", "inventory"):
        print(f"{table}: {db.execute(f'SELECT COUNT(*) FROM {table}').fetchone()[0]}")
