from datetime import datetime, timezone

def current_datetime():
    return datetime.now()

def current_utc_datetime():
    return datetime.now(timezone.utc)

def format_datetime(value, fmt="%Y-%m-%d %H:%M:%S"):
    return value.strftime(fmt)