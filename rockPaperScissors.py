import random
import pandas as pd

options = ["rock", "paper", "scissors"]

play_again = True

while play_again:
    user_choice = input("Enter a choice (rock, paper, scissors): ").lower()

    if user_choice not in options:
        print("Invalid choice. Please enter right choice.")
        continue

    computer_choice = random.choice(options)

    print(f"You chose {user_choice} and computer choice is {computer_choice}.")

    if user_choice == computer_choice:
        print("It's tie...")
        play_again = True

    elif (
            user_choice == "rock" and computer_choice == "scissors" or user_choice == "paper" and computer_choice ==
            "rock"
            or user_choice == "scissors" and computer_choice == "paper"):
        print("You WIN!")
        play_again = False

    else:
        print("You LOSE! :(")
        play_again = False
