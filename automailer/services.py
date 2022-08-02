from smtplib import SMTP, SMTPException

import logging
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from automailer.config.settings import EMAIL_SETTINGS


class EmailService:
    def __init__(self):
        self.smtp_server = EMAIL_SETTINGS['smtp_server']
        self.smtp_port = EMAIL_SETTINGS['smtp_port']
        self.smtp_user = EMAIL_SETTINGS['smtp_user']
        self.smtp_password = EMAIL_SETTINGS['smtp_password']

    def send_email(self, to_address, subject, body):
        try:
            msg = MIMEMultipart()
            msg['From'] = self.smtp_user
            msg['To'] = to_address
            msg['Subject'] = subject
            msg.attach(MIMEText(body, 'plain'))

            with SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.smtp_user, self.smtp_password)
                server.sendmail(self.smtp_user, to_address, msg.as_string())
            logging.info(f'Email sent to {to_address}')
        except SMTPException as e:
            logging.error(f'Error sending email: {e}')
