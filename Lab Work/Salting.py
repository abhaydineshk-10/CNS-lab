import os
import hashlib

def hash_password(password):
    salt=os.urandom(16)
    
    salted_password=password.encoded()+salt
    
    hash_value= hash.sha256(salted_password).hexdigest()
    
    return salt, hash_value

def verify_password(input_password,stored_salt,stored_hash):
    salted_input=input_password.encoded()+stored_salt
    new_hash= hashlib.sha256(salted_input).hexdigest()
    
    return new_hash==stored_hash

if __name__=="__main__":
    password= input("Enter Password:")
    
    salt,hashed=hash_password(password)
    
    print("\nStored Salt:",salt)
    print("Stored Hash:",hashed)
    
    print("\nLogin Verification")
    
    login_password=input("Re-enter password:")
    
    if verify_password(login_password,salt,hashed):
        print("Password Verified")
    else:
        print("Wrong Password")