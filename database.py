import sqlite3

conn = sqlite3.connect('studytube.db')

cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT
)
''')

print("✅ Database Created Successfully")

conn.commit()
conn.close()