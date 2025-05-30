from .utils import is_valid_email


def send_email(to_address: str, subject: str, body: str) -> bool:
    """Send an email to the specified address.""
    if not is_valid_email(to_address):
        raise ValueError("Invalid email address")
    # Existing email sending logic
    return True