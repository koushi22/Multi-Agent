import bcrypt
from typing import Optional

from database import create_user, get_user_by_email


def hash_password(password: str) -> bytes:
    """Hash a plaintext password for secure storage."""
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())


def verify_password(password: str, hashed_password: bytes) -> bool:
    """Verify a plaintext password against a stored hashed password."""
    return bcrypt.checkpw(password.encode("utf-8"), hashed_password)


def register_user(name: str, email: str, password: str, learning_goal: str) -> Optional[int]:
    """Register a new user in the database. Returns user id if successful."""
    existing_user = get_user_by_email(email)
    if existing_user:
        return None

    hashed_password = hash_password(password)
    return create_user(name, email, hashed_password.decode("utf-8"), learning_goal)


def authenticate_user(email: str, password: str) -> Optional[dict]:
    """Authenticate a user and return their profile if credentials are valid."""
    user_record = get_user_by_email(email)
    if not user_record:
        return None

    hashed_password = user_record["password"].encode("utf-8")
    if not verify_password(password, hashed_password):
        return None

    return {
        "id": user_record["id"],
        "name": user_record["name"],
        "email": user_record["email"],
        "learning_goal": user_record["learning_goal"],
    }
