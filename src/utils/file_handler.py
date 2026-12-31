
import re
from pathlib import Path
from uuid import uuid4


class FileHandler:

    @staticmethod
    def save_uploaded_file(
        uploaded_file,
        destination_dir="data/documents"
    ):

        # Validate uploaded file
        if uploaded_file is None:
            raise ValueError(
                "No file was provided."
            )

        if not hasattr(uploaded_file, "name"):
            raise ValueError(
                "Uploaded file must have a filename."
            )

        original_name = Path(
            str(uploaded_file.name)
        ).name

        if not original_name:
            raise ValueError(
                "Invalid filename."
            )

        if Path(original_name).suffix.lower() != ".pdf":
            raise ValueError(
                "Only PDF files are supported."
            )

        # Read uploaded file content
        if not hasattr(uploaded_file, "getbuffer"):
            raise ValueError(
                "Uploaded file content is invalid."
            )

        file_content = uploaded_file.getbuffer()

        if not file_content:
            raise ValueError(
                "Uploaded PDF file is empty."
            )

        # Create a safe filename
        original_stem = Path(original_name).stem

        safe_stem = re.sub(
            r"[^A-Za-z0-9._-]+",
            "_",
            original_stem
        ).strip("._")

        if not safe_stem:
            safe_stem = "document"

        unique_id = uuid4().hex[:8]

        filename = (
            f"{safe_stem}_{unique_id}.pdf"
        )

        # Create destination directory
        destination = Path(destination_dir)

        destination.mkdir(
            parents=True,
            exist_ok=True
        )

        file_path = destination / filename

        # Save without overwriting an existing file
        with open(file_path, "xb") as file:
            file.write(file_content)

        return str(file_path)

    @staticmethod
    def list_documents(
        directory="data/documents"
    ):

        folder = Path(directory)

        folder.mkdir(
            parents=True,
            exist_ok=True
        )

        return [
            str(file)
            for file in folder.glob("*.pdf")
            if file.is_file()
        ]

    @staticmethod
    def delete_file(file_path):

        if not file_path:
            return False

        path = Path(file_path)

        if (
            path.exists()
            and path.is_file()
            and path.suffix.lower() == ".pdf"
        ):
            path.unlink()
            return True

        return False
