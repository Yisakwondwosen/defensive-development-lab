from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
import logging

# Initialize the hasher with professional-grade parameters
# These parameters control memory usage, iterations, and parallelism
ph = PasswordHasher(memory_cost=65536, time_cost=3, parallelism=4)

def hash_password(password: str) -> str:
    """
    Hashes a password using Argon2id. 
    Argon2 automatically handles salting.
    """
    return ph.hash(password)

def verify_password(hashed_password: str, provided_password: str) -> bool:
    """
    Verifies a password against a hash.
    Protects against timing attacks.
    """
    try:
        return ph.verify(hashed_password, provided_password)
    except VerifyMismatchError:
        return False
    except Exception as e:
        logging.error(f"Unexpected error during verification: {e}")
        return False