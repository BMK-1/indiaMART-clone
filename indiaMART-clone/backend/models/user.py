class User:
    def __init__(self, username, password, email):
        self.username = username
        self.password = password
        self.email = email

    def __repr__(self):
        return f"<User {self.username}>"

    def check_password(self, password):
        return self.password == password

    def to_dict(self):
        return {
            "username": self.username,
            "email": self.email
        }