import os

class EmailConfig:
    def __init__(self):
        self.smtp_server = os.getenv('SMTP_SERVER', 'smtp.example.com')
        self.smtp_port = int(os.getenv('SMTP_PORT', 587))
        self.smtp_user = os.getenv('SMTP_USER', 'user@example.com')
        self.smtp_password = os.getenv('SMTP_PASSWORD', 'password')

    def get_smtp_server(self):
        return self.smtp_server

    def get_smtp_port(self):
        return self.smtp_port

    def get_smtp_user(self):
        return self.smtp_user

    def get_smtp_password(self):
        return self.smtp_password