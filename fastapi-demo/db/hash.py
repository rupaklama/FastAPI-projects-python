
# passlib is a password hashing library
from passlib.context import CryptContext

# Use bcrypt_sha256 to safely support passwords longer than bcrypt's 72-byte limit.
# Keep bcrypt in the context so existing bcrypt hashes still verify.
pwd_context = CryptContext(schemes=["bcrypt_sha256", "bcrypt"], deprecated="auto")

class Hash:
    @staticmethod
    def bcrypt(password: str):
        # Hash the password using bcrypt and return the hashed password
        return pwd_context.hash(password)

    @staticmethod
    def verify(plain_password, hashed_password):
        # Verify that the plain password matches the hashed password
        return pwd_context.verify(plain_password, hashed_password)
 
