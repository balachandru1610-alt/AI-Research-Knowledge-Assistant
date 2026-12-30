
import unittest

from src.utils.validators import Validators


class TestValidators(unittest.TestCase):

    def test_valid_query(self):
        self.assertTrue(Validators.validate_query("Research AI"))

    def test_empty_query(self):
        self.assertFalse(Validators.validate_query(""))

    def test_whitespace_query(self):
        self.assertFalse(Validators.validate_query("   "))

    def test_invalid_query_type(self):
        self.assertFalse(Validators.validate_query(123))

    def test_pdf_validation_without_file(self):
        self.assertFalse(Validators.validate_pdf_file(None))

    def test_file_size_without_file(self):
        self.assertFalse(Validators.validate_file_size(None))


if __name__ == "__main__":
    unittest.main()
