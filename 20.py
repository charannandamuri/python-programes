# 19. Function with Default Arguments
# Demonstrates optional parameters with default values.
def send_message(message, recipient, sender="system"):
    print(f"To: {recipient}, From: {sender} - Message: {message}")

send_message("Server is down", "admin@site.com")
send_message("Lunch today?", "colleague@site.com", sender="me@site.com")