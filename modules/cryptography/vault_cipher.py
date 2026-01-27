from cryptography.fernet import Fernet
import os

class DataCipher:
    """
    Handles Symmetric Encryption for sensitive data at rest.
    Uses AES-256 in CBC mode via the Fernet specification.
    """
    def __init__(self, key=None):
        # In a real VPS environment, the key would come from an Env Var
        self.key = key or Fernet.generate_key()
        self.cipher = Fernet(self.key)

    def encrypt_data(self, sensitive_info: str) -> bytes:
        """Encrypts a string into a secure ciphertext."""
        return self.cipher.encrypt(sensitive_info.encode())

    def decrypt_data(self, ciphertext: bytes) -> str:
        """Decrypts ciphertext back to the original string."""
        return self.cipher.decrypt(ciphertext).decode()