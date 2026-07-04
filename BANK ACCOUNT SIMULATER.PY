# Bank Account Simulator

# 1. Initialize global variables
balance = 0.0
account_holder = ""

def create_account():
    """Sets up the account holder's name."""
    global account_holder
    print("\n--- Welcome to Python Bank ---")
    account_holder = input("Enter your name to open an account: ")
    print(f"Account successfully created for {account_holder}!")

def check_balance():
    """Displays the current balance."""
    print(f"\nAvailable Balance: ${balance:.2f}")

def deposit():
    """Handles depositing money into the account."""
    global balance
    try:
        amount = float(input("\nEnter amount to deposit: $"))
        if amount > 0:
            balance += amount
            print(f"${amount:.2f} deposited successfully!")
        else:
            print("Error: Deposit amount must be greater than zero.")
    except ValueError:
        print("Error: Invalid input. Please enter a valid number.")

def withdraw():
    """Handles withdrawing money with a check for insufficient funds."""
    global balance
    try:
        amount = float(input("\nEnter amount to withdraw: $"))
        if amount > balance:
            print("Error: Insufficient funds!")
        elif amount <= 0:
            print("Error: Withdrawal amount must be greater than zero.")
        else:
            balance -= amount
            print(f"${amount:.2f} withdrawn successfully!")
    except ValueError:
        print("Error: Invalid input. Please enter a valid number.")

# 2. Main Program Loop
def main():
    create_account()
    
    while True:
        print("\n" + "="*30)
        print("          BANK MENU          ")
        print("="*30)
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ")
        
        if choice == '1':
            check_balance()
        elif choice == '2':
            deposit()
        elif choice == '3':
            withdraw()
        elif choice == '4':
            print(f"\nThank you for banking with us, {account_holder}! Goodbye.")
            break
        else:
            print("Invalid choice! Please select a valid option from 1 to 4.")

# Run the program
if __name__ == "__main__":
    main() 