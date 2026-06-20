from weasyprint import HTML


class PDFGenerator:

    @staticmethod
    def generate(
        html_content,
        output_path
    ):

        HTML(
            string=html_content
        ).write_pdf(
            output_path
        )

        return output_path