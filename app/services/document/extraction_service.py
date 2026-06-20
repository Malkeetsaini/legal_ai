from app.services.document.parser_service import (
    ParserService
)

from app.services.document.ocr_service import (
    OCRService
)


class ExtractionService:

    @staticmethod
    def process_document(
        file_path
    ):

        is_scanned = (
            ParserService.is_scanned_pdf(
                file_path
            )
        )

        if is_scanned:

            text = (
                OCRService.extract_text(
                    file_path
                )
            )

            pages = 0

        else:

            text, pages = (
                ParserService.extract_text(
                    file_path
                )
            )

        return text, pages