import sqlite3

conn = sqlite3.connect("text_processor.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS texts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    text_chunk TEXT,
    sentiment_score INTEGER,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()
conn.close()

print("Database and table created successfully!")