
from pathlib import Path


class FileHandler:

    @staticmethod
    def save_uploaded_file(uploaded_file, destination_dir="data/documents"):

        destination = Path(destination_dir)
        destination.mkdir(parents=True, exist_ok=True)

        filename = Path(uploaded_file.name).name

        if not filename:
            raise ValueError("Invalid filename.")

        file_path = destination / filename

        with open(file_path, "wb") as file:
            file.write(uploaded_file.getbuffer())

        return str(file_path)

    @staticmethod
    def list_documents(directory="data/documents"):

        folder = Path(directory)
        folder.mkdir(parents=True, exist_ok=True)

        return [
            str(file)
            for file in folder.glob("*.pdf")
            if file.is_file()
        ]

    @staticmethod
    def delete_file(file_path):

        path = Path(file_path)

        if path.exists() and path.is_file():
            path.unlink()
            return True

        return False
