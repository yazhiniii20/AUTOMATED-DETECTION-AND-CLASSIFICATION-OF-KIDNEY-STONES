from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

password = "test123"
print(f"Password length: {len(password)}")
print(f"Truncated length: {len(password[:72])}")

try:
    hashed = pwd_context.hash(password[:72])
    print(f"Hashing successful!")
    print(f"Hash: {hashed[:50]}...")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
