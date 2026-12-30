
from pathlib import Path
from pypdf import PdfReader


class DocumentLoader:

    def load_pdf(self, file_path):

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(
                f"PDF file not found: {file_path}"
            )

        reader = PdfReader(str(path))

        documents = []

        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""

            if text.strip():
                documents.append({
                    "page": page_number,
                    "text": text
                })

        return documents
