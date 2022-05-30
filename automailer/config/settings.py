import os

class Settings:
    def __init__(self):
        self.email_server = os.getenv('EMAIL_SERVER', 'smtp.example.com')
        self.email_port = int(os.getenv('EMAIL_PORT', 587))
        self.email_user = os.getenv('EMAIL_USER', 'user@example.com')
        self.email_password = os.getenv('EMAIL_PASSWORD', 'password')
        self.default_from_email = os.getenv('DEFAULT_FROM_EMAIL', 'noreply@example.com')