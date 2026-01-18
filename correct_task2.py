# Write your corrected implementation for Task 2 here.
# Do not modify `task2.py`.


def count_valid_emails(emails):
    """
    Count valid email addresses in a list.

    A valid email must:
    - Be a string
    - Contain exactly one '@'
    - Have non-empty local and domain parts

    Args:
    emails (list): List of email candidates.

    Returns:
    int: Number of valid email addresses.
    """
    count = 0

    for email in emails:
        if isinstance(email, str):
            parts = email.split("@")
            if len(parts) == 2 and all(parts):
                count += 1

    return count
