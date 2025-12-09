import sys
sys.path.insert(0, 'backend')

from backend.auth import get_password_hash, verify_password

# Test password
test_password = "testpass123"

# Hash it
hashed = get_password_hash(test_password[:72])
print(f"Hashed password: {hashed}")

# Verify with full password
result1 = verify_password(test_password, hashed)
print(f"Verify with full password: {result1}")

# Verify with truncated password
result2 = verify_password(test_password[:72], hashed)
print(f"Verify with truncated password: {result2}")
