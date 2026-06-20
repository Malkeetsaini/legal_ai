import os

from fastapi import UploadFile

from app.utils.file_utils import (
    generate_filename
)

UPLOAD_DIR = "uploads/original"


class FileService:

    @staticmethod
    async def save_file(
        file: UploadFile
    ):

        filename = generate_filename(
            file.filename
        )

        filepath = os.path.join(
            UPLOAD_DIR,
            filename
        )

        content = await file.read()

        with open(
            filepath,
            "wb"
        ) as buffer:
            buffer.write(content)

        return (
            filename,
            filepath,
            len(content)
        )