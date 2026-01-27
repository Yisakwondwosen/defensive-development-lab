import unittest
from modules.crypto_vault import hash_password, verify_password

class TestAuthSecurity(unittest.TestCase):
    def test_password_hashing_integrity(self):
        password = "EthiopiaTech2026!"  # nosec
        h_pass = hash_password(password)
        
        # Ensure we aren't storing plain text
        self.assertNotEqual(password, h_pass)
        # Ensure verification works
        self.assertTrue(verify_password(h_pass, password))
        # Ensure wrong password fails
        self.assertFalse(verify_password(h_pass, "wrong_pass"))

if __name__ == "__main__":
    unittest.main()