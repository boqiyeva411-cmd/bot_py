import sqlite3
from datetime import datetime
from typing import Any

import config


class Database:
    def __init__(self):
        # config.sqlite_db_path orqali SQLite bazasiga ulanamiz
        db_path = getattr(config, "sqlite_db_path", "database.db")
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row  # Natijalarni dict ko'rinishida olish uchun
        self.create_tables()

    def create_tables(self):
        cursor = self.conn.cursor()
        # MongoDB 'user' collection o'rniga SQLite 'users' jadvali
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                chat_id INTEGER,
                username TEXT,
                first_name TEXT,
                last_name TEXT,
                last_interaction TEXT,
                first_seen TEXT,
                current_chat_mode TEXT,
                current_dialog_id TEXT,
                n_available_tokens INTEGER,
                n_used_tokens INTEGER
            )
        ''')
        self.conn.commit()

    def check_if_user_exists(self, user_id: int, raise_exception: bool = False):
        cursor = self.conn.cursor()
        cursor.execute("SELECT 1 FROM users WHERE user_id = ?", (user_id,))
        exists = cursor.fetchone() is not None

        if not exists and raise_exception:
            raise ValueError(f"User {user_id} does not exist")
        return exists

    def add_new_user(
        self,
        user_id: int,
        chat_id: int,
        username: str = "",
        first_name: str = "",
        last_name: str = "",
    ):
        if not self.check_if_user_exists(user_id):
            now = datetime.now().isoformat()
            cursor = self.conn.cursor()
            cursor.execute('''
                INSERT INTO users (
                    user_id, chat_id, username, first_name, last_name, 
                    last_interaction, first_seen, current_chat_mode, 
                    n_available_tokens, n_used_tokens
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                user_id, chat_id, username, first_name, last_name, 
                now, now, "auto", 10000, 0
            ))
            self.conn.commit()

    def get_user_attribute(self, user_id: int, key: str):
        self.check_if_user_exists(user_id, raise_exception=True)
        cursor = self.conn.cursor()
        
        # Ruxsat berilgan ustunlarni tekshirish (SQL injection xavfsizligi uchun)
        allowed_keys = {
            "chat_id", "username", "first_name", "last_name", 
            "last_interaction", "first_seen", "current_chat_mode", 
            "current_dialog_id", "n_available_tokens", "n_used_tokens"
        }
        if key not in allowed_keys:
            raise ValueError(f"User {user_id} does not have a value for {key}")

        cursor.execute(f"SELECT {key} FROM users WHERE user_id = ?", (user_id,))
        row = cursor.fetchone()
        
        if row is None:
            raise ValueError(f"User {user_id} does not exist")
            
        return row[key]

    def set_user_attribute(self, user_id: int, key: str, value: Any):
        self.check_if_user_exists(user_id, raise_exception=True)
        
        allowed_keys = {
            "chat_id", "username", "first_name", "last_name", 
            "last_interaction", "first_seen", "current_chat_mode", 
            "current_dialog_id", "n_available_tokens", "n_used_tokens"
        }
        if key not in allowed_keys:
            raise ValueError(f"Invalid attribute key {key}")

        cursor = self.conn.cursor()
        cursor.execute(f"UPDATE users SET {key} = ? WHERE user_id = ?", (value, user_id))
        self.conn.commit()