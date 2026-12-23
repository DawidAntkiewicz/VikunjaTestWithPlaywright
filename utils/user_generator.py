import secrets
import string

class UserGenerator:
    def __init__(self):
        self.alphabet = string.ascii_letters + string.digits
        self.username = ''.join(secrets.choice(self.alphabet) for i in range(8))
        self.password = ''.join(secrets.choice(self.alphabet) for i in range(8))
        self.id = str(secrets.randbelow(100))
        self.email = f"{self.username}@gg.com"

test = UserGenerator()
print(f"{test.password}")
print(f"{test.id}")
print(f"{test.email}")
