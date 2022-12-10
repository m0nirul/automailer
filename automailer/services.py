from .send_email import EmailService


class ServiceManager:
    def __init__(self):
        self.email_service = EmailService()

    def send_email(self, to_address, subject, body, html_body=None):
        self.email_service.send_email(to_address, subject, body, html_body)