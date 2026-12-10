"""Retry policy for a small example queue."""

MAX_ATTEMPTS = 3
INITIAL_DELAY_SECONDS = 2


def retry_delay_seconds(failed_attempt):
    """Return the delay before another attempt, or None when exhausted."""
    if failed_attempt < 1:
        raise ValueError("attempt numbers start at one")
    if failed_attempt >= MAX_ATTEMPTS:
        return None
    return INITIAL_DELAY_SECONDS * 2 ** (failed_attempt - 1)
