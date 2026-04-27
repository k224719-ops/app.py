# app.py
import os
import ast

# FIX 1: Use environment variables instead of hardcoded strings
# In a real app, you'd set these in your OS or a .env file
username_db = os.getenv("APP_USER", "admin")
password_db = os.getenv("APP_PASS", "secure_default_change_me")

def login():
    print("=== Login System ===")
    user = input("Enter username: ")
    pwd = input("Enter password: ")

    # Basic comparison (In production, use password hashing like bcrypt)
    if user == username_db and pwd == password_db:
        print("Login successful!")
    else:
        print("Invalid credentials")

def show_secret():
    # FIX 2: Fetch secrets from environment variables, never hardcode them
    secret_key = os.getenv("APP_SECRET_KEY", "fallback_secret_for_dev_only")
    print("Secret Key accessed successfully.") 

def insecure_eval():
    # FIX 3: Use ast.literal_eval() instead of eval()
    # literal_eval only handles strings, numbers, tuples, lists, dicts, booleans, and None.
    # It cannot execute system commands like eval() can.
    data = input("Enter a Python literal (e.g., [1, 2, 3]) to parse: ")
    try:
        result = ast.literal_eval(data)
        print("Result:", result)
    except (ValueError, SyntaxError):
        print("Error: Invalid or unsafe input.")

def main():
    while True:
        print("\n1. Login")
        print("2. Show Secret")
        print("3. Run Safe Eval")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            login()
        elif choice == "2":
            show_secret()
        elif choice == "3":
            insecure_eval()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid option")

if __name__ == "__main__":
    main()
