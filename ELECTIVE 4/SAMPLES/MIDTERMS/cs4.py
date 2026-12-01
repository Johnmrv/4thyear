balance = 10000



def deposit(balance):
    while True:
        try:
            amount = float(input("Enter deposit amount: "))
            if amount <= 0:
                raise ValueError("Amount must be positive.")
            
            balance += amount
            print("Deposit successful.")
            return balance
        except ValueError as e:
            print("Invalid input:", e)


def withdraw(balance):
    while True:
        try:
            amount = float(input("Enter withdrawal amount: "))
            if amount <= 0:
                raise ValueError("Amount must be positive.")
            if amount > balance:
                raise ValueError("Insufficient balance.")

            balance -= amount
            print("Withdrawal successful.")
            return balance
        except ValueError as e:
            print("Invalid input:", e)


def checkBalance(balance):
    print(f"Current balance: ₱{balance:.2f}")


while True:

    print()
    print("========== BANK MENU ==========")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")
    print("===============================")

    choice = input("Enter your choice: ")

    if choice == "1":
        balance = deposit(balance)

    elif choice == "2":
        balance = withdraw(balance)

    elif choice == "3":
        checkBalance(balance)

    elif choice == "4":
        print("Thank you for using the program.")
        break

    else:
        print("Invalid choice.")












