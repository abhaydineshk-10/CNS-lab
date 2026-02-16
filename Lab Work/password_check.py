import re

def password_strength(password):
    issues = []
    
    if len(password) < 8:
        issues.append("Password is too short")
    if not re.search("[A-Z]", password):
        issues.append("Password should have at least one uppercase letter")
    if not re.search("[a-z]", password):
        issues.append("Password should have at least one lowercase letter")
    if not re.search("[0-9]", password):
        issues.append("Password should have at least one digit")
    if not re.search(r"[!@#$%^&*(),.?{}|<>]", password):
        issues.append("Password should have at least one special character")
    
    if issues:
        return "Weak password:\n" + "\n".join(issues)
    else:
        return "Password is strong"

user_password = input("Enter a password to check its strength: ")
print(password_strength(user_password))