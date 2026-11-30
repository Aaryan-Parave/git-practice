# Simple Banking Application using Functions

Balance = 10000
def Show_Balance():
    print(f"Your current balance is: {Balance}")

def Deposit():
    deposite_amount = int(input("Enter the amount you want to deposite: "))
    global Balance
    Balance += deposite_amount
    print(f"Deposite successful. NewBalance is; {Balance}")

def Withdraw():
    withdraw_amount = int(input("Enter the amount you want to withdraw: "))
    global Balance
    if withdraw_amount > Balance:
        print("Insufficient balance.")
    else:
        Balance -= withdraw_amount
        print(f"Withdraw successfully. New Balance is {Balance}")


while True:
    print("\n---MENU---")
    print("Enter 1 for show balance")
    print("Enter 2 for deposit") 
    print("Enter 3 for withdrawal")
    print("Enter 0 for Exit")
    choice = input("Enter Your Choice: ")
    try:
        match choice:
            case "1":
                Show_Balance()
            case "2":
                Deposit()
            case "3":
                Withdraw()
            case "0":
                print("Exiting the program.")
                break
            case _:
                print("Invalid choice")
    except ValueError:
        print("Invalid input. Please enter a valid number.")