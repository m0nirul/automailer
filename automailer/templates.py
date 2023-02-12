import os
import jinja2


class EmailTemplate:
    def __init__(self, template_name, template_dir='templates'):
        self.template_dir = template_dir
        self.template_name = template_name
        self.template_path = os.path.join(self.template_dir, self.template_name)
        self.template = self._load_template()

    def _load_template(self):
        try:
            with open(self.template_path, 'r') as file:
                template_str = file.read()
            return jinja2.Template(template_str)
        except FileNotFoundError:
            raise Exception(f'Template {self.template_name} not found in {self.template_dir}')

    def render(self, context):
        return self.template.render(context)

