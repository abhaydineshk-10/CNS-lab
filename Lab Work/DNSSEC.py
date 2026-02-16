import hashlib

def sign_data(data):
    return hashlib.sha256(data.encode()).hexdigest()

original_domain = input("Enter Original domain name: ")
signature = sign_data(original_domain)
print("\nGenerated DNS Signature:", signature)

recieved_domain = input("\nEnter Received domain name: ")
verify_signature = sign_data(recieved_domain)

if verify_signature == signature:
    print("\nDNSSEC Verification Successful: Data is authentic.")
else:
    print("\nDNSSEC Verification Failed: Data has been modified.")