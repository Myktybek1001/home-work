import sqlite3
from config import db_path
from db import queries
from datetime import datetime

def init_db():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute(queries.CREATE_TASK)
    conn.commit()
    conn.close()

def add_task(task_text):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute(queries.INSERT_TASK, (task_text, created_at))
    conn.commit()
    task_id = cursor.lastrowid
    conn.close()
    return task_id, created_at

def get_tasks(filter_type='all'):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    if filter_type == 'completed':
        cursor.execute(queries.SELECT_TASKS_COMPLETED)
    elif filter_type == 'uncompleted':
        cursor.execute(queries.SELECT_TASKS_UNCOMPLETED)
    else:
        cursor.execute(queries.SELECT_TASKS)

    tasks = cursor.fetchall()
    conn.close()
    return tasks

def update_task(task_id, new_task=None, completed=None):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    if new_task is not None:
        cursor.execute(queries.UPDATE_TASK, (new_task, task_id))
    if completed is not None:
        cursor.execute("UPDATE tasks SET completed = ? WHERE id = ?", (completed, task_id))
    conn.commit()
    conn.close()

def delete_task(task_id):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute(queries.DELETE_TASK, (task_id,))
    conn.commit()
    conn.close()

