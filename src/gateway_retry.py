"""Synthetic Payment Gateway v2 retry stub for PAY-104 (PAY-1)."""

def retry_delay_seconds(attempt: int) -> int:
    return min(8, 2 ** attempt)
