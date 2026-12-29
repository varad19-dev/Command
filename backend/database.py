
import sqlite3
from pathlib import Path


DB_PATH = Path(__file__).resolve().parent / "command.db"



def create_table():
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS missions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            deadline TEXT NOT NULL,
            priority TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()



def add_mission(title, deadline, priority):
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO missions (title, deadline, priority)
        VALUES (?, ?, ?)
    """, (title, deadline, priority))

    connection.commit()
    connection.close()



def get_missions():
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM missions")
    missions = cursor.fetchall()

    connection.close()
    return missions



def get_mission_by_id(mission_id):
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM missions WHERE id = ?",
        (mission_id,)
    )

    mission = cursor.fetchone()

    connection.close()
    return mission



def update_mission(mission_id, title, deadline, priority):
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE missions
        SET title = ?, deadline = ?, priority = ?
        WHERE id = ?
    """, (title, deadline, priority, mission_id))

    connection.commit()
    connection.close()

def delete_mission(mission_id):
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("DELETE FROM missions WHERE id = ?", (mission_id,))
    connection.commit()
    connection.close()