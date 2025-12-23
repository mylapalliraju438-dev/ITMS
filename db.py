import sqlite3

conn = sqlite3.connect("traffic.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS drivers (
    vehicle_no TEXT PRIMARY KEY,
    speed INTEGER,
    signal_jump INTEGER,
    rash_score INTEGER,
    penalty INTEGER
)
""")

conn.commit()
conn.close()

print("Database created successfully")
