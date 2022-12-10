from smtplib import SMTP, SMTPAuthenticationError, SMTPException

import logging
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from .config.settings import EMAIL_CONFIG


class EmailService:
    def __init__(self):
        self.smtp_server = EMAIL_CONFIG['smtp_server']
        self.smtp_port = EMAIL_CONFIG['smtp_port']
        self.username = EMAIL_CONFIG['username']
        self.password = EMAIL_CONFIG['password']

    def send_email(self, to_address, subject, body, html_body=None):
        try:
            with SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.username, self.password)
                msg = MIMEMultipart('alternative')
                msg['Subject'] = subject
                msg['From'] = self.username
                msg['To'] = to_address

                part1 = MIMEText(body, 'plain')
                msg.attach(part1)

                if html_body:
                    part2 = MIMEText(html_body, 'html')
                    msg.attach(part2)

                server.sendmail(self.username, to_address, msg.as_string())
                logging.info(f'Email sent to {to_address}')
        except SMTPAuthenticationError:
            logging.error('Failed to login')
        except SMTPException as e:
            logging.error(f'Error sending email: {e}')