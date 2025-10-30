from passlib.context import CryptContext

# Use bcrypt-only to avoid requiring the argon2 backend in environments
# where argon2_cffi isn't installed. If you'd prefer argon2, install
# the dependency with: pip install argon2_cffi
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    """Hash a plain-text password."""
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain-text password against a hashed password."""
    return pwd_context.verify(plain_password, hashed_password)
