# Helper functions for validating input
def is_email(s: str) -> bool:
    return '@' in s and '.' in s