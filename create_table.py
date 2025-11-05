import sqlite3

# Connect or create database
con = sqlite3.connect("addressbook.db")

# Create table
con.execute("""
CREATE TABLE IF NOT EXISTS Address (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT,
    address TEXT
)
""")

print("✅ Table created successfully!")

con.close()
