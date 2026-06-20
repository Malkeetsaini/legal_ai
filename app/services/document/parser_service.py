import fitz


class ParserService:

    @staticmethod
    def extract_text(
        file_path: str
    ):

        document = fitz.open(file_path)

        full_text = ""

        total_pages = len(document)

        for page in document:

            full_text += page.get_text()

        return (
            full_text,
            total_pages
        )



    @staticmethod
    def is_scanned_pdf(
        file_path
    ):

        document = fitz.open(
            file_path
        )

        first_page = document[0]

        text = first_page.get_text()

        return len(text.strip()) < 50