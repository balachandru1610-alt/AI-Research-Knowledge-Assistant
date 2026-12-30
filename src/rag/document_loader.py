
from pathlib import Path
from pypdf import PdfReader
from pypdf.errors import PdfReadError


class DocumentLoader:

    def load_pdf(self, file_path):

        # Validate file path
        if not file_path:
            raise ValueError(
                "PDF file path cannot be empty."
            )

        path = Path(file_path)

        # Check whether file exists
        if not path.exists():
            raise FileNotFoundError(
                f"PDF file not found: {file_path}"
            )

        # Check whether the path is a file
        if not path.is_file():
            raise ValueError(
                "The provided path is not a file."
            )

        # Validate PDF extension
        if path.suffix.lower() != ".pdf":
            raise ValueError(
                "Only PDF files are supported."
            )

        try:
            reader = PdfReader(str(path))

            # Check encrypted PDF
            if reader.is_encrypted:
                raise ValueError(
                    "Encrypted PDF files are not supported."
                )

            documents = []

            # Extract text page by page
            for page_number, page in enumerate(
                reader.pages,
                start=1
            ):

                text = page.extract_text() or ""

                if text.strip():
                    documents.append({
                        "page": page_number,
                        "text": text.strip()
                    })

            if not documents:
                raise ValueError(
                    "No extractable text found in the PDF."
                )

            return documents

        except PdfReadError as error:
            raise ValueError(
                f"Unable to read PDF file: {error}"
            ) from error
