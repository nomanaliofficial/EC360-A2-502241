import hashlib, hmac, os

USERS_DB = {}

def register_user(email: str, password: str) -> dict:
    if email in USERS_DB:
        return {"status": 409, "error": "An account with this email already exists"}
    salt = os.urandom(16).hex()
    pwd_hash = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 100000).hex()
    token = hmac.new(b"quickcart-secret", email.encode(), hashlib.sha256).hexdigest()
    USERS_DB[email] = {"password_hash": pwd_hash, "salt": salt, "verified": False, "token": token}
    return {"status": 201, "data": {"email": email, "status": "pending_verification", "token": token}}
