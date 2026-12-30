
from src.database.db_manager import DatabaseManager


class ChatHistory:

    def __init__(self, db_manager=None):
        self.db_manager = db_manager or DatabaseManager()

    def save_message(self, session_id, role, message):
        with self.db_manager.get_connection() as connection:
            connection.execute(
                """
                INSERT INTO chat_history
                (session_id, role, message)
                VALUES (?, ?, ?)
                """,
                (session_id, role, message)
            )

        return True

    def get_history(self, session_id):
        with self.db_manager.get_connection() as connection:
            cursor = connection.execute(
                """
                SELECT role, message, created_at
                FROM chat_history
                WHERE session_id = ?
                ORDER BY id
                """,
                (session_id,)
            )

            return cursor.fetchall()

    def clear_history(self, session_id):
        with self.db_manager.get_connection() as connection:
            connection.execute(
                "DELETE FROM chat_history WHERE session_id = ?",
                (session_id,)
            )

        return True
