# Basic Rock Paper Scissors game in Python
import random

print("---Welcome to Rock-Paper-Scissors Game!---")
print("Winning Rules")
print("Rock vs Paper -> Paper wins")
print("Rock vs Scissors -> Rock wins")
print("Paper vs Scissors -> Scissors wins") 

choices = ["rock", "paper", "scissors"]

while True:
    user_choice = input("\n Enter your choice (rock, paper, scissors) or exit to quite:").lower()

    computer_choice = random.choice(choices)
    print(f"\nComputer chose: {computer_choice}")

    try:
        if user_choice == computer_choice:
            print(f"Both chose {user_choice}, it's a tie!")
        elif user_choice == "rock":
            if computer_choice == "scissors":
                print("Rock Wins, You Won 😁")
            else:
                print("Paper Wins, Yoou loose ~_~!")
        elif user_choice == "paper":
            if computer_choice == "rock":
                print("Paper Wins, You Won ;)")
            else:
                print("Scissors Wins, Yoou loose 😒!")
        elif user_choice == "scissors":
                    if computer_choice == "paper":
                        print("Scissors Wins. You Won 😜")
                    else:
                        print("Rock Wins, Yoou loose ~_~!")
        elif user_choice == "exit":
            print("Exiting the Program")
            break
        else:
            print("Invalid input. Please enter rock, paper, scissors or exit.")
    except Exception as e:
         print("An Error Occured:", str(e))