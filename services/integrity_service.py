from storage.sync_manager import verify

def ensure_integrity(rid):
    if not verify(rid):
        raise Exception("Integrity check failed")
