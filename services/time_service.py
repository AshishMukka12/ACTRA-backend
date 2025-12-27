from datetime import datetime

def is_access_valid(expiry):
    return datetime.utcnow() <= expiry
