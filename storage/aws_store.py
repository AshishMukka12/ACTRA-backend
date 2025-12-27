AWS = {}

def upload(rid, data):
    AWS[rid] = data

def download(rid):
    return AWS.get(rid)
