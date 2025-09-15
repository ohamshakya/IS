import hashlib
import getpass
import random
import string
import time


users = {}

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register_user():
    username = input("Enter new username: ")
    if username in users:
        print(" Username already exists.")
        return
    password = getpass.getpass("Enter password: ")
    confirm = getpass.getpass("Confirm password: ")
    if password != confirm:
        print(" Passwords do not match.")
        return
    users[username] = hash_password(password)
    print("User registered successfully.")

otp_store = {} 

def generate_otp(username):
    otp = random.randint(100000, 999999)
    otp_store[username] = (otp, time.time())
    print(f" OTP sent to {username}: {otp}")

def verify_otp(username):
    if username not in otp_store:
        print("No OTP generated.")
        return False
    otp, timestamp = otp_store[username]
    if time.time() - timestamp > 60:
        print(" OTP expired.")
        return False
    user_input = input("Enter the OTP: ")
    if user_input == str(otp):
        print("OTP verified.")
        return True
    else:
        print(" Incorrect OTP.")
        return False


def login():
    username = input("Enter username: ")
    password = getpass.getpass("Enter password: ")
    if users[username] != hash_password(password):
        print("Incorrect password.")
        return
    print("Password verified.")
    print(hash_password(password))
    
    generate_otp(username)
    if verify_otp(username):
        print(f"Welcome, {username}! Authentication successful.")
    else:
        print("Authentication failed.")


def main():
    register_user()
    login()
if __name__ == "__main__":
    main()