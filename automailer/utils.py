from email_validator import validate_email, EmailNotValidError


def validate_emails(emails):
    """Validate a list of emails.

    Args:
        emails (list): List of email addresses to validate.

    Returns:
        list: Validated email addresses.

    Raises:
        ValueError: If any email is invalid.
    """
    valid_emails = []
    for email in emails:
        try:
            v = validate_email(email)
            valid_emails.append(v.email)
        except EmailNotValidError as e:
            raise ValueError(f'Invalid email: {email}')
    return valid_emails