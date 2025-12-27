def authorize(user, resource, action):
    return action in resource.permissions.get(user.role, [])
