
from src.database.db_manager import DatabaseManager


class DocumentStore:

    def __init__(self, db_manager=None):
        self.db_manager = db_manager or DatabaseManager()

    def add_document(self, filename, file_path):
        with self.db_manager.get_connection() as connection:
            cursor = connection.execute(
                """
                INSERT INTO documents (filename, file_path)
                VALUES (?, ?)
                """,
                (filename, str(file_path))
            )

            return cursor.lastrowid

    def get_documents(self):
        with self.db_manager.get_connection() as connection:
            cursor = connection.execute(
                """
                SELECT id, filename, file_path, uploaded_at
                FROM documents
                ORDER BY id DESC
                """
            )

            return cursor.fetchall()

    def delete_document(self, document_id):
        with self.db_manager.get_connection() as connection:
            cursor = connection.execute(
                "DELETE FROM documents WHERE id = ?",
                (document_id,)
            )

            return cursor.rowcount > 0
