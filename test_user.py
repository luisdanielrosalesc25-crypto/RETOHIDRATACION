from models.user_model import register_user, login_user

# Test registration
print("Testing registration...")
success, message = register_user("John Doe", "john@example.com", 25, "password123")
print(f"Register: {success}, {message}")

# Test login with correct password
print("Testing login with correct password...")
success, message = login_user("john@example.com", "password123")
print(f"Login: {success}, {message}")

# Test login with wrong password
print("Testing login with wrong password...")
success, message = login_user("john@example.com", "wrongpass")
print(f"Login: {success}, {message}")

# Test login with non-existent user
print("Testing login with non-existent user...")
success, message = login_user("nonexistent@example.com", "password123")
print(f"Login: {success}, {message}")