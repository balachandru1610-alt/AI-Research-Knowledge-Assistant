
class Validators:

    @staticmethod
    def validate_query(query):

        if not isinstance(query, str):
            return False

        return bool(query.strip())

    @staticmethod
    def validate_pdf_file(uploaded_file):

        if uploaded_file is None:
            return False

        filename = uploaded_file.name.lower()

        return filename.endswith(".pdf")

    @staticmethod
    def validate_file_size(uploaded_file, max_size_mb=10):

        if uploaded_file is None:
            return False

        max_size_bytes = max_size_mb * 1024 * 1024

        return uploaded_file.size <= max_size_bytes
