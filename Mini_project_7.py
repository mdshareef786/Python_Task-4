# Mini Project 7: Bank Account System
# Concepts: Functions, Dictionary
# 👉 Simulate bank operations.
# Requirements:
# Create account (name, balance)
# Deposit money
# Withdraw money
# Check balance

# -- Stored accounts
accounts = {}

# -- Create account
def create_account(accounts, account_id, name, balance=0):
    if account_id in accounts:
        print("="*50)
        print(f"  Account ID '{account_id}' already exists.")
        print("="*50)
    elif balance < 0:
        print("="*50)
        print("  Initial balance cannot be negative.")
        print("="*50)
    else:
        accounts[account_id] = {
            "name"        : name,
            "balance"     : balance,
            "transactions": []
        }
        print("="*50)
        print(f"  Account created successfully!")
        print(f"  Account ID : {account_id}")
        print(f"  Name       : {name}")
        print(f"  Balance    : Rs.{balance:.2f}")
        print("="*50)
    return accounts


# -- Deposit money
def deposit(accounts, account_id, amount):
    if account_id not in accounts:
        print("="*50)
        print("  Account not found.")
        print("="*50)
    elif amount <= 0:
        print("="*50)
        print("  Deposit amount must be greater than 0.")
        print("="*50)
    else:
        accounts[account_id]["balance"] += amount
        accounts[account_id]["transactions"].append(f"Deposited  : Rs.{amount:.2f}")
        print("="*50)
        print(f"  Rs.{amount:.2f} deposited successfully.")
        print(f"  New Balance : Rs.{accounts[account_id]['balance']:.2f}")
        print("="*50)
    return accounts


# -- Withdraw money
def withdraw(accounts, account_id, amount):
    if account_id not in accounts:
        print("="*50)
        print("  Account not found.")
        print("="*50)
    elif amount <= 0:
        print("="*50)
        print("  Withdrawal amount must be greater than 0.")
        print("="*50)
    elif accounts[account_id]["balance"] < amount:
        print("="*50)
        print("  Insufficient balance.")
        print(f"  Available Balance : Rs.{accounts[account_id]['balance']:.2f}")
        print("="*50)
    else:
        accounts[account_id]["balance"] -= amount
        accounts[account_id]["transactions"].append(f"Withdrawn  : Rs.{amount:.2f}")
        print("="*50)
        print(f"  Rs.{amount:.2f} withdrawn successfully.")
        print(f"  New Balance : Rs.{accounts[account_id]['balance']:.2f}")
        print("="*50)
    return accounts


# -- Check balance
def check_balance(accounts, account_id):
    if account_id not in accounts:
        print("="*50)
        print("  Account not found.")
        print("="*50)
    else:
        name    = accounts[account_id]["name"]
        balance = accounts[account_id]["balance"]
        print("="*50)
        print(f"  Account ID : {account_id}")
        print(f"  Name       : {name}")
        print(f"  Balance    : Rs.{balance:.2f}")
        print("="*50)


# -- Transaction history
def transaction_history(accounts, account_id):
    if account_id not in accounts:
        print("="*50)
        print("  Account not found.")
        print("="*50)
    else:
        transactions = accounts[account_id]["transactions"]
        name         = accounts[account_id]["name"]
        print("\n" + "="*50)
        print(f"  Transaction History — {name}")
        print("="*50)
        if not transactions:
            print("  No transactions found.")
        else:
            for index, transaction in enumerate(transactions, start=1):
                print(f"  {index}. {transaction}")
        print("="*50)


# -- Display all accounts
def display_accounts(accounts):
    if not accounts:
        print("="*50)
        print("  No accounts found.")
        print("="*50)
    else:
        print("\n" + "="*65)
        print(f"  {'Account ID':<15} {'Name':<20} {'Balance':>15}")
        print("-"*65)
        for account_id, details in accounts.items():
            print(f"  {account_id:<15} {details['name']:<20} Rs.{details['balance']:>12.2f}")
        print("="*65)



if __name__ == "__main__":
    running = True

    while running:
        print("\n" + "="*50)
        print("        BANK ACCOUNT SYSTEM")
        print("="*50)
        print("   1. Create Account")
        print("   2. Deposit Money")
        print("   3. Withdraw Money")
        print("   4. Check Balance")
        print("   5. Transaction History")
        print("   6. Display All Accounts")
        print("   7. Exit")
        print("="*50)
        choice = input("   Select an option: ")

        if choice == "1":
            account_id = input("   Enter account ID   : ")
            name       = input("   Enter name         : ")
            balance    = float(input("   Enter init balance : Rs."))
            create_account(accounts, account_id, name, balance)

        elif choice == "2":
            account_id = input("   Enter account ID : ")
            amount     = float(input("   Enter amount     : Rs."))
            deposit(accounts, account_id, amount)

        elif choice == "3":
            account_id = input("   Enter account ID : ")
            amount     = float(input("   Enter amount     : Rs."))
            withdraw(accounts, account_id, amount)

        elif choice == "4":
            account_id = input("   Enter account ID : ")
            check_balance(accounts, account_id)

        elif choice == "5":
            account_id = input("   Enter account ID : ")
            transaction_history(accounts, account_id)

        elif choice == "6":
            display_accounts(accounts)

        elif choice == "7":
            print("="*50)
            print("  Thank you for using our Bank!")
            print("="*50)
            running = False

        else:
            print("="*50)
            print("  Invalid option. Choose 1 to 7.")
            print("="*50)