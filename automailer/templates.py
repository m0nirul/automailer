import os
import jinja2


class EmailTemplate:
    def __init__(self, template_name, context=None):
        self.template_name = template_name
        self.context = context or {}
        self.template_dir = os.path.join(os.path.dirname(__file__), 'templates')

    def render(self):
        template_loader = jinja2.FileSystemLoader(searchpath=self.template_dir)
        template_env = jinja2.Environment(loader=template_loader)
        template = template_env.get_template(self.template_name)
        return template.render(self.context)
