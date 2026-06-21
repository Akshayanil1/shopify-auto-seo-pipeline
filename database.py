import sqlite3
import os

DB_PATH = 'kanban.db'

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id TEXT NOT NULL,
            product_title TEXT NOT NULL,
            task_type TEXT NOT NULL,
            status TEXT DEFAULT 'todo',
            seo_score INTEGER,
            seo_notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def add_tasks_for_product(product_id, product_title, seo_data):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    tasks = ["Design Poster", "Edit Promo Video", "Fix SEO Description"]
    
    for task in tasks:
        cursor.execute('''
            INSERT INTO tasks (product_id, product_title, task_type, seo_score, seo_notes)
            VALUES (?, ?, ?, ?, ?)
        ''', (product_id, product_title, task, seo_data.get('score'), seo_data.get('notes')))
        
    conn.commit()
    conn.close()

def get_all_tasks():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM tasks ORDER BY created_at DESC')
    rows = cursor.fetchall()
    conn.close()
    return [dict(ix) for ix in rows]

def update_task_status(task_id, status):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('UPDATE tasks SET status = ? WHERE id = ?', (status, task_id))
    conn.commit()
    conn.close()
