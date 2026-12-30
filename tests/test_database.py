
import unittest
import tempfile
from pathlib import Path

from src.database.db_manager import DatabaseManager
from src.database.chat_history import ChatHistory
from src.database.document_store import DocumentStore


class TestDatabase(unittest.TestCase):

    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        database_path = Path(self.temp_directory.name) / "test.db"

        self.db = DatabaseManager(database_path)
        self.chat = ChatHistory(self.db)
        self.documents = DocumentStore(self.db)

    def tearDown(self):
        self.temp_directory.cleanup()

    def test_save_and_get_chat(self):
        self.chat.save_message("session-1", "user", "Hello AI")

        history = self.chat.get_history("session-1")

        self.assertEqual(len(history), 1)
        self.assertEqual(history[0][0], "user")
        self.assertEqual(history[0][1], "Hello AI")

    def test_clear_chat_history(self):
        self.chat.save_message("session-1", "user", "Hello")
        self.chat.clear_history("session-1")

        history = self.chat.get_history("session-1")

        self.assertEqual(len(history), 0)

    def test_add_and_get_document(self):
        document_id = self.documents.add_document(
            "sample.pdf",
            "data/documents/sample.pdf"
        )

        documents = self.documents.get_documents()

        self.assertGreater(document_id, 0)
        self.assertEqual(len(documents), 1)
        self.assertEqual(documents[0][1], "sample.pdf")

    def test_delete_document(self):
        document_id = self.documents.add_document(
            "sample.pdf",
            "data/documents/sample.pdf"
        )

        result = self.documents.delete_document(document_id)

        self.assertTrue(result)
        self.assertEqual(len(self.documents.get_documents()), 0)


if __name__ == "__main__":
    unittest.main()

