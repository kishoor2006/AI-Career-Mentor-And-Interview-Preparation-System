import sqlite3
import os

def init_db(db_path="careermentor.db"):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    ''')
    
    # Create resumes table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS resumes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT NOT NULL,
            job_role TEXT,
            ats_score INTEGER DEFAULT 0
        )
    ''')
    
    # Create interviews table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS interviews (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT,
            answer TEXT,
            score INTEGER DEFAULT 0,
            feedback TEXT
        )
    ''')
    
    conn.commit()
    conn.close()
    print("Database careermentor.db initialized successfully!")

if __name__ == "__main__":
    init_db()
