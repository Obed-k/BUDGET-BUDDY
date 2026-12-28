import hashlib
import secrets

class User:
    def __init__(self, username, password_hash, salt):
        self.username = username
        self.password_hash = password_hash
        self.salt = salt

    @staticmethod
    def hash_password(password, salt): # Mixes the salt with the password and scrambles it
        return hashlib.sha256((salt + password).encode()).hexdigest()

    
    @staticmethod # Makes a brand new user with a random salt
    def create(username, password):
        salt = secrets.token_hex(16)
        password_hash = User.hash_password(password, salt)
        return User(username, password_hash, salt)
    
    
    def check_password(self, password): # Returns True if the password typed in matches
        return User.hash_password(password, self.salt) == self.password_hash

    
    def to_dict(self):
        return {
            "username": self.username,
            "password_hash": self.password_hash,
            "salt": self.salt
        }
    @staticmethod
    def from_dict(data):
        return User(data["username"], data["password_hash"], data["salt"])

def sign_up(users, username, password):
    if username in users:
        return "That username is already taken."
    if len(password) < 6:
        return "Password must be at least 6 characters."
    users[username] = User.create(username, password)
    return None



def log_in(users, username, password): # Returns the User if login works, otherwise None
    if username not in users:
        return None
    user = users[username]
    if user.check_password(password):
        return user
    return None

if __name__ == "__main__":
    users = {}

    print(sign_up(users, "akhil", "budget123"))
    print(sign_up(users, "akhil", "another1"))
    print(sign_up(users, "obed", "abc"))

    print(log_in(users, "akhil", "budget123") is not None)
    print(log_in(users, "akhil", "wrongpass") is not None)
    print(users["akhil"].to_dict())