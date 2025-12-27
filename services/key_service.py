from cryptography.fernet import Fernet
from datetime import datetime, timedelta

class KeyManager:
    def __init__(self):
        self.rotate()

    def rotate(self):
        self.key = Fernet.generate_key()
        self.cipher = Fernet(self.key)
        self.expiry = datetime.utcnow() + timedelta(minutes=30)

    def encrypt(self, data):
        return self.cipher.encrypt(data)

    def decrypt(self, data):
        if datetime.utcnow() > self.expiry:
            self.rotate()
        return self.cipher.decrypt(data)
