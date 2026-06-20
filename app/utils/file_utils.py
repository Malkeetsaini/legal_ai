import uuid
import os


def generate_filename(
    original_name: str
):

    extension = os.path.splitext(
        original_name
    )[1]

    return (
        str(uuid.uuid4())
        + extension
    )