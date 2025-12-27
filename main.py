from fastapi import FastAPI
from datetime import datetime, timedelta

from models.user import User
from models.resource import Resource
from services.access_service import authorize
from services.time_service import is_access_valid
from services.risk_service import calculate_risk, risk_decision
from services.key_service import KeyManager
from services.integrity_service import ensure_integrity
from services.audit_service import log
from services.notification_service import notify
from storage.sync_manager import replicate

app = FastAPI()
km = KeyManager()

@app.post("/actra/access")
def actra_access():
    user = User(
        "user01",
        "analyst",
        {"new_location": False, "failed_attempts": 1, "unknown_device": False}
    )

    resource = Resource(
        "doc001",
        {"analyst": ["read"], "admin": ["read", "audit"]},
        datetime.utcnow() + timedelta(minutes=10)
    )

    encrypted = km.encrypt(b"ACTRA Secure Cloud Document")
    replicate(resource.resource_id, encrypted)

    risk = calculate_risk(user.attributes)
    if risk_decision(risk) == "BLOCK":
        notify(user, "Access blocked")
        return {"status": "DENIED"}

    if not authorize(user, resource, "read"):
        return {"status": "UNAUTHORIZED"}

    if not is_access_valid(resource.expiry):
        return {"status": "EXPIRED"}

    ensure_integrity(resource.resource_id)

    data = km.decrypt(encrypted).decode()

    log(user, "read", resource, risk)
    notify(user, "Access granted")

    return {"status": "SUCCESS", "risk": risk, "data": data}
