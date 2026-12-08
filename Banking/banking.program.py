# banking program

balance = 0
is_running = True

def show_balance():
    print(f"You balance is ${balance:.2f}")

def deposit():
    amount = float(input("Enter a amount to deposit: "))
    if amount < 0:
        print("You can't deposit a negative number.")
        return 0
    else:
        print(f"You have deposit ${amount:.2f}")
        return amount

def withdraw():
    amount = float(input("Enter a amount to withdraw: "))
    if amount > balance:
        print("Insufficient funds")
        return 0
    else:
        return amount

while is_running:
    print("1.Balance")
    print("2.Deposit")
    print("3.Withdraw")
    print("4.Exit")

    choice = int(input("Enter a choice(1-4): "))

    if choice == 1:
        show_balance()
    elif choice == 2:
        balance += deposit()
    elif choice == 3:
        balance -= withdraw()
    elif choice == 4:
        is_running = False
    else:
        print("Invalid choice, select a number between (1-4).")

print("Good bye ! Have a nice day !")



