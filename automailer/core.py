from automailer.templates import EmailTemplate


class EmailService:
    def __init__(self):
        self.templates = {}

    def add_template(self, name: str, template_string: str):
        self.templates[name] = EmailTemplate(template_string)

    def render_template(self, name: str, context: dict) -> str:
        if name in self.templates:
            return self.templates[name].render(context)
        else:
            raise ValueError(f'Template {name} not found')
