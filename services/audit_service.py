def log(user, action, resource, risk):
    print("AUDIT:", user.user_id, action, resource.resource_id, risk)
