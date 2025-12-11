import logging


# Email configuration
EMAIL_SETTINGS = {
    'FROM_EMAIL': 'no-reply@automailer.com',
    'SMTP_SERVER': 'smtp.example.com',
    'SMTP_PORT': 587,
    'SMTP_USER': 'your_email@example.com',
    'SMTP_PASSWORD': 'your_email_password'
}

# Logging configuration
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Additional settings can be added here