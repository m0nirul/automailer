from string import Template


class EmailTemplate:
    def __init__(self, template_string: str):
        self.template = Template(template_string)

    def render(self, context: dict) -> str:
        return self.template.safe_substitute(context)
