import easyocr

from pdf2image import convert_from_path


class OCRService:

    reader = easyocr.Reader(
        ["en"],
        gpu=False
    )

    @staticmethod
    def extract_text(
        pdf_path
    ):

        pages = convert_from_path(
            pdf_path
        )

        full_text = ""

        for page in pages:

            results = OCRService.reader.readtext(
                page
            )

            for item in results:

                full_text += item[1] + " "

        return full_text