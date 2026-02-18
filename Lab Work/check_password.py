import re

def check_password_strength(password):
    if len(password)<8:
        return "Weak: Password should be atleast 8 characters."
    if not re.search("[a-z]",password):
        return "Weak: Password should have atleast 1 lowercase letter."
    if not re.search("[A-Z]",password):
        return "Weak: Password should have atleast 1 uppercase letter."
    if not re.search("[0-9]",password):
        return "Weak: Password should have atleast 1 digit."
    if not re.search("[!@#$%^&*()_:{}|<>]"):
        return "Weak: Password should atleast 1 special character."
    return "Strong Password!"

password=input("Enter your password:")
print(check_password_strength(password))
 