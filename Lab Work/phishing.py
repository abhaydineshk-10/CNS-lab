def detect_phising(email_content):
    phising_keywords=['win','free','urgent','claim','password']
    found_keywords=[word for word in phising_keywords if word in email_content.lower()]
    if found_keywords:
        return f"Potential phising detected! Keywords found:{found_keywords}"
    else:
        return"Email seems safe."
    
email="Click here to win a free Iphone by updating your password!"
print(detect_phising(email))