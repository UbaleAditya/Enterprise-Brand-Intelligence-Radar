import sqlite3
import pandas as pd
import random

# 1. Connect to (or create) the database file
conn = sqlite3.connect('data/brand_intelligence.db')
cursor = conn.cursor()

# 2. Create the table structure
cursor.execute('''
    CREATE TABLE IF NOT EXISTS feedback (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        Raw_Text TEXT,
        Category TEXT,
        Timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
''')

# 3. Generate and Insert Industry Data
categories = ['Price', 'Customer Service', 'Product Quality', 'Delivery', 'UI/UX']
samples = [
    "Delivery was late", "Amazing quality", "Too expensive", 
    "Support was helpful", "App keeps crashing", "Great value"
]

for _ in range(1500):
    text = random.choice(samples)
    cat = random.choice(categories)
    cursor.execute("INSERT INTO feedback (Raw_Text, Category) VALUES (?, ?)", (text, cat))

conn.commit()
conn.close()
print("✅ Database 'brand_intelligence.db' created with 1,500 records!")