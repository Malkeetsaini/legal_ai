from app.models.template import (
    Template
)


class TemplateRepository:

    @staticmethod
    def get_by_id(
        db,
        template_id
    ):

        return (
            db.query(Template)
            .filter(
                Template.id
                == template_id
            )
            .first()
        )