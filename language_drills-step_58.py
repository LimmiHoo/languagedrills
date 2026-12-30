# === Stage 58: Роли доступа ===
# Project: LanguageDrills
class Role:
    def __init__(self, name, permissions):
        self.name = name
        self.permissions = set(permissions)

    def can_modify(self, action):
        return action in self.permissions


class Reader(Role):
    def __init__(self, username="reader"):
        super().__init__(username, {"read"})

    def can_modify(self, action):
        return False


class Editor(Role):
    def __init__(self, username="editor"):
        super().__init__(username, {"read", "create", "update", "delete"})


def check_permission(user, action):
    if user is None:
        raise PermissionError("No user")
    if not user.can_modify(action):
        raise PermissionError(f"{user.name} cannot {action}")
    return True


def authorize(user, action):
    try:
        check_permission(user, action)
        return True
    except PermissionError:
        return False


class DataStore:
    def __init__(self):
        self.items = {}

    def add(self, user, item):
        if not authorize(user, "create"):
            return None
        self.items[item.id] = item
        return item

    def update(self, user, item):
        if not authorize(user, "update"):
            return None
        if item.id not in self.items:
            return None
        self.items[item.id] = item
        return item

    def delete(self, user, item):
        if not authorize(user, "delete"):
            return None
        if item.id not in self.items:
            return None
        del self.items[item.id]
        return True


class User:
    def __init__(self, username, role):
        self.username = username
        self.role = role

    def __repr__(self):
        return f"User({self.username}, {self.role.name})"
