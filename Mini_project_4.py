# Mini Project 4: Login & User Validation
# Concepts: Dictionary, Condition
# Basic authentication system.
# Requirements:
# Store users (username & password)
# Take login input
# Validate credentials
# Print success or failure message

# -- Stored users (username: password)
users = {
    "Rakesh"  : "rakesh@123",
    "Sathish" : "sathish@456",
    "Karthik" : "karthik@789"
}

# -- Register new user
def register(users, username, password):
    if username in users:
        print("="*40)
        print("  Username already exists.")
        print("="*40)
    else:
        users[username] = password
        print("="*40)
        print(f"  '{username}' registered successfully.")
        print("="*40)
    return users


# -- Validate credentials
def login(users, username, password):
    print("="*40)
    if username not in users:
        print("  User not found. Please register.")
        print("="*40)
        return False
    elif users[username] != password:
        print("  Incorrect password. Try again.")
        print("="*40)
        return False
    else:
        print(f"  Welcome back, {username}!")
        print("  Login successful.")
        print("="*40)
        return True


# -- Display all users
def display_users(users):
    print("\n" + "="*40)
    print(f"  {'#':<5} {'Username':<20}")
    print("-"*40)
    for index, username in enumerate(users, start=1):
        print(f"  {index:<5} {username:<20}")
    print("="*40 + "\n")



if __name__ == "__main__":
    max_attempts = 3
    running      = True                

    while running:                          
        print("\n" + "="*40)
        print("   1. Register")
        print("   2. Login")
        print("   3. Display Users")
        print("   4. Exit")
        print("="*40)
        choice = input("   Select an option: ")

        if choice == "1":
            username = input("   Enter username : ")
            password = input("   Enter password : ")
            register(users, username, password)

        elif choice == "2":
            attempts = 0
            username = input("   Enter username : ")
            while attempts < max_attempts:
                password = input("   Enter password : ")
                if login(users, username, password):
                    running = False          
                    break                 
                else:
                    attempts  += 1
                    remaining  = max_attempts - attempts
                    if remaining > 0:
                        print(f"  {remaining} attempt(s) remaining.")
                    else:
                        print("="*40)
                        print("  Too many failed attempts.")
                        print("  Account temporarily locked.")
                        print("="*40)

        elif choice == "3":
            display_users(users)

        elif choice == "4":
            print("="*40)
            print("  Thank You!")
            print("="*40)
            running = False        

        else:
            print("="*40)
            print("  Invalid option. Choose 1 to 4.")
            print("="*40)
