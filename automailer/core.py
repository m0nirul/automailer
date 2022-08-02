from automailer.templates import render_template
from automailer.services import EmailService
from automailer.config.settings import EMAIL_TRIGGERS


class Automailer:
    def __init__(self):
        self.email_service = EmailService()

    def process_triggers(self):
        for trigger in EMAIL_TRIGGERS:
            if trigger['condition']:
                subject = trigger['subject']
                body = render_template(trigger['template'])
                self.email_service.send_email(trigger['to'], subject, body)
