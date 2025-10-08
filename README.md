# AutoMailer

## Overview
AutoMailer is a Python project designed to automate the sending of emails based on triggers and templates. It supports template-based email generation, event-triggered emails, and recurring email scheduling.

## Features
- **Template-based email generation**: Create and send emails using predefined templates.
- **Event-triggered emails**: Send emails in response to specific events or triggers.
- **Recurring email scheduling**: Schedule emails to be sent at regular intervals.

## Installation
To install AutoMailer, you can use pip:
```bash
pip install automailer
```

## Usage
### Sending an Email
Here is an example of how to send an email using a template:
```python
from automailer.send_email import send_email
from automailer.templates import load_template

# Load a template
template = load_template('sample_template.html')

# Send an email
send_email(
    to='recipient@example.com',
    subject='Test Email',
    body=template.render(name='John Doe')
)
```

### Scheduling a Recurring Email
To schedule a recurring email, you can use the scheduler:
```python
from automailer.scheduler import schedule_email

# Schedule an email to be sent every day at 9 AM
schedule_email(
    to='recipient@example.com',
    subject='Daily Update',
    body='This is a daily update email.',
    schedule='0 9 * * *'
)
```

## Configuration
You can configure AutoMailer by modifying the settings in `automailer/config/settings.py`.

## Contributing
Contributions are welcome! Please open an issue or submit a pull request.
