class User:
    def __init__(self, username, role):
        self.username = username
        self.role = role

    def is_admin(self):
        return self.role == "admin"

    def is_voter(self):
        return self.role == "voter"