# app.py

# Simple vulnerable login system (for testing purposes only)

# Hardcoded credentials (BAD PRACTICE)
username_db = "admin"
password_db = "12345"

def login():
    print("=== Login System ===")
    user = input("Enter username: ")
    pwd = input("Enter password: ")

    # No hashing, plain text comparison (BAD)
    if user == username_db and pwd == password_db:
        print("Login successful!")
    else:
        print("Invalid credentials")

def show_secret():
    # Hardcoded secret (BAD)
    secret_key = "MY_SUPER_SECRET_KEY_ABC123"
    print("Secret Key:", secret_key)

def insecure_eval():
    # Taking user input and directly evaluating it (VERY BAD)
    data = input("Enter something to evaluate: ")
    print("Result:", eval(data))

def main():
    while True:
        print("\n1. Login")
        print("2. Show Secret")
        print("3. Run Eval")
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
