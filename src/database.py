import sqlite3

class DatabaseRepository:
    def __init__(self, db_path: str):
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()
        self._create_table()

    def _create_table(self):
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS comments (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                message TEXT NOT NULL
            )
        ''')
        self.conn.commit()

    def get_by_id(self, comment_id: int):
        self.cursor.execute("SELECT * FROM comments WHERE id = ?", (comment_id,))
        row = self.cursor.fetchone()
        return dict(row) if row else None

    def get_by_name(self, username: str):
        self.cursor.execute("SELECT * FROM comments WHERE name = ?", (username,))
        rows = self.cursor.fetchall()
        return [dict(row) for row in rows]

    def add(self, comment_id: int, username: str, message: str) -> bool:
        if not isinstance(comment_id, int) or not isinstance(username, str) or not isinstance(message, str):
            raise TypeError("Неверные типы данных")
        if len(username) > 256 or len(message) > 8096:
            raise ValueError("Превышена максимальная длина строки")
        try:
            self.cursor.execute(
                "INSERT INTO comments (id, name, message) VALUES (?, ?, ?)",
                (comment_id, username, message)
            )
            self.conn.commit()
            return True
        except sqlite3.IntegrityError:
            raise sqlite3.IntegrityError(f"Комментарий с ID {comment_id} уже существует")

    def update(self, comment_id: int, new_message: str) -> bool:
        if len(new_message) > 8096:
            raise ValueError("Превышена максимальная длина сообщения")
        self.cursor.execute("SELECT id FROM comments WHERE id = ?", (comment_id,))
        if not self.cursor.fetchone():
            return False
        self.cursor.execute("UPDATE comments SET message = ? WHERE id = ?", (new_message, comment_id))
        self.conn.commit()
        return True

    def delete(self, comment_id: int) -> bool:
        self.cursor.execute("SELECT id FROM comments WHERE id = ?", (comment_id,))
        if not self.cursor.fetchone():
            return False
        self.cursor.execute("DELETE FROM comments WHERE id = ?", (comment_id,))
        self.conn.commit()
        return True