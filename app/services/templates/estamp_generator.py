import os
import uuid

from app.services.templates.template_mapper import (
    TemplateMapper
)

from app.services.templates.pdf_generator import (
    PDFGenerator
)


class EStampGenerator:

    @staticmethod
    def generate(
        template_file,
        entity_data
    ):

        html = (
            TemplateMapper.render(
                template_file,
                entity_data
            )
        )

        filename = (
            str(uuid.uuid4())
            + ".pdf"
        )

        output_path = os.path.join(
            "uploads/generated",
            filename
        )

        PDFGenerator.generate(
            html,
            output_path
        )

        return output_path