import secrets
import string

ALPHABET = string.ascii_letters + string.digits
CODE_LENGTH = 7


def new_code() -> str:
    """Random, non-sequential code: 62**7 (about 3.5 trillion) possibilities, so links can't be enumerated."""
    return "".join(secrets.choice(ALPHABET) for _ in range(CODE_LENGTH))
