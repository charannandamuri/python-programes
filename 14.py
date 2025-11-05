# 14. Dictionary Methods (.get(), .items())
# Demonstrates safer access with .get() and iteration with .items().
user = {
    "username": "coder123",
    "email": "coder@example.com"
}

# .get() avoids an error if the key doesn't exist
print(f"Username: {user.get('username')}")
print(f"Location: {user.get('location', 'N/A')}") # With default

# .items() is used to loop over keys and values
print("\nUser details:")
for key, value in user.items():
    print(f"  {key}: {value}")