def dumpster_diving(file_content):
    sensitive_info=['password','credit card','ssn','account number']
    found_info=[info for info in sensitive_info if file_content.lower()]
    if found_info:
        return f"Sensitive information found:{found_info}"
    else:
        return f"No sensitive information detected."
    
file_data="My password is 123456 and account number is 975678424."
print(dumpster_diving(file_data))