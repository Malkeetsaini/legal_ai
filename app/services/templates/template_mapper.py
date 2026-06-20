from jinja2 import Environment
from jinja2 import FileSystemLoader


class TemplateMapper:

    @staticmethod
    def render(
        template_name,
        data
    ):

        env = Environment(
            loader=FileSystemLoader(
                "app/templates"
            )
        )

        template = env.get_template(
            template_name
        )

        return template.render(
            **data
        )