from automailer.utils import validate_emails
from smtplib import SMTP
from email.mime.text import MIMEText


def send_email(subject, body, to_emails, from_email):
    """Send an email.

    Args:
        subject (str): The subject of the email.
        body (str): The body of the email.
        to_emails (list): List of recipient email addresses.
        from_email (str): The sender's email address.
    """
    # Validate emails
    validate_emails(to_emails)
    validate_emails([from_email])

    # Create the email message
    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = from_email
    msg['To'] = ', '.join(to_emails)

    # Send the email
    with SMTP('localhost') as server:
        server.sendmail(from_email, to_emails, msg.as_string())