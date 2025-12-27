import hashlib
from storage.aws_store import upload as aws_u, download as aws_d
from storage.azure_store import upload as az_u, download as az_d

def replicate(rid, data):
    aws_u(rid, data)
    az_u(rid, data)

def verify(rid):
    a = aws_d(rid)
    b = az_d(rid)
    return a and b and hashlib.sha256(a).hexdigest() == hashlib.sha256(b).hexdigest()
