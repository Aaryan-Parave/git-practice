# Simple Banking Application

Balance = 10000

while True:
    choice = input("Enter 's' for show balance, 'd' for deposit or 'w' for withdrawal and Enter e for Exit: ")
    match choice:
        case "s":
            print(f"Your current balance is: {Balance}")
        case "d":
            deposite_amount = int(input("Enter the amount you want to deposite: "))
            Balance += deposite_amount
            print(f"Deposite successful. NewBalance is; {Balance}")
        case "w":
            withdraw_amount = int(input("Enter the amount you want to withdraw: "))
            if withdraw_amount > Balance:
                print("Insufficient balance.")
            else:
                Balance -= withdraw_amount
                print(f"Withdraw successfully. New Balance is {Balance}")
        case "e":
            print("Exiting the program.")
            break
        case _:
            print("Invalid choice")