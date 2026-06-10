import re

# Test data
email = "shru@gmail.com"
phone = "9876543210"

# Regular Expression Patterns
email_pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
phone_pattern = r"^[0-9]{10}$"

# Email validation
if re.match(email_pattern, email):
    print("Valid Email")
else:
    print("Invalid Email")

# Phone validation
if re.match(phone_pattern, phone):
    print("Valid Phone Number")
else:
    print("Invalid Phone Number")