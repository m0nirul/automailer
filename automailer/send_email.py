import logging
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from automailer.config.settings import EMAIL_SETTINGS


logger = logging.getLogger(__name__)


def send_email(to_address, subject, body, html=None):
    """Send an email with the given subject, body, and optional HTML content."
    try:
        # Configure the email
        msg = MIMEMultipart('alternative')
        msg['From'] = EMAIL_SETTINGS['FROM_EMAIL']
        msg['To'] = to_address
        msg['Subject'] = subject

        # Attach the body and HTML content
        msg.attach(MIMEText(body, 'plain'))
        if html:
            msg.attach(MIMEText(html, 'html'))

        # Send the email
        with smtplib.SMTP(EMAIL_SETTINGS['SMTP_SERVER'], EMAIL_SETTINGS['SMTP_PORT']) as server:
            server.starttls()
            server.login(EMAIL_SETTINGS['SMTP_USER'], EMAIL_SETTINGS['SMTP_PASSWORD'])
            server.sendmail(EMAIL_SETTINGS['FROM_EMAIL'], to_address, msg.as_string())
        logger.info(f'Email sent successfully to {to_address}')
    except Exception as e:
        logger.error(f'Failed to send email to {to_address}: {e}')
        raise