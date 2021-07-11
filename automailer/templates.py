import os


class TemplateLoader:
    def __init__(self, template_dir: str):
        self.template_dir = template_dir

    def load_template(self, template_name: str) -> str:
        template_path = os.path.join(self.template_dir, template_name)
        if not os.path.exists(template_path):
            raise FileNotFoundError(f'Template {template_name} not found.')
        with open(template_path, 'r') as file:
            return file.read()