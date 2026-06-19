# Simple ATM System

balance = 10000  # Initial balance
pin = "1234"

print("===== ATM SYSTEM =====")

entered_pin = input("Enter your PIN: ")

if entered_pin != pin:
    print("Incorrect PIN. Access denied.")
else:
    while True:
        print("\n===== MENU =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            print(f"Your current balance is: ₹{balance:.2f}")

        elif choice == "2":
            amount = float(input("Enter amount to deposit: ₹"))
            if amount > 0:
                balance += amount
                print(f"₹{amount:.2f} deposited successfully.")
                print(f"New balance: ₹{balance:.2f}")
            else:
                print("Invalid amount.")

        elif choice == "3":
            amount = float(input("Enter amount to withdraw: ₹"))
            if amount <= 0:
                print("Invalid amount.")
            elif amount > balance:
                print("Insufficient balance.")
            else:
                balance -= amount
                print(f"₹{amount:.2f} withdrawn successfully.")
                print(f"Remaining balance: ₹{balance:.2f}")

        elif choice == "4":
            print("Thank you for using the ATM. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")