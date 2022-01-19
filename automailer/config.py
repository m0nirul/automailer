import os

class Config:
    def __init__(self):
        self.email_host = os.getenv('EMAIL_HOST', 'smtp.example.com')
        self.email_port = int(os.getenv('EMAIL_PORT', 587))
        self.email_user = os.getenv('EMAIL_USER', 'user@example.com')
        self.email_password = os.getenv('EMAIL_PASSWORD', 'password')
        self.sender_email = os.getenv('SENDER_EMAIL', 'noreply@example.com')