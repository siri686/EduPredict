# Create students table with all required columns
import sqlite3

conn = sqlite3.connect("database.db")
c = conn.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    attendance INTEGER,
    assignment INTEGER,
    ppt INTEGER,
    mid_exam INTEGER,
    level TEXT
)
""")

conn.commit()
conn.close()

print("✅ Database fixed successfully")

