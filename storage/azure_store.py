AZURE = {}

def upload(rid, data):
    AZURE[rid] = data

def download(rid):
    return AZURE.get(rid)
