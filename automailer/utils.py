import re

EMAIL_REGEX = re.compile(r'(^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$)'"


def is_valid_email(email: str) -> bool:
    """Validate the email address format.""
    return re.match(EMAIL_REGEX, email) is not None