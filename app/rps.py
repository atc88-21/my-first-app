# I asked ChatGPT to extract my Mod A code from Google Colab into this .py file and adapt the player name lookup to run locally.

import os
import random

PLAYER_NAME = os.getenv("PLAYER_NAME", "Anthony")

print(f"Welcome {PLAYER_NAME}, to our Rock Paper Scissors Game!")

play_again_options = ["yes","no"]
play_again_choice = "yes"
player_score = 0
computer_score = 0
tie_count = 0
game_count = 0
choices = ["rock","paper","scissors"]

while play_again_choice == "yes":
    player_choice = input("Input your choice: rock, paper, or scissors.").lower()
    while player_choice not in choices:
        print("Please enter a valid game choice.")
        player_choice = input("Input your choice: rock, paper, or scissors.").lower()
    print(f"User choice: {player_choice.title()}")
    computer_choice = random.choice(choices)
    print(f"Computer choice: {computer_choice.title()}")
    if player_choice == computer_choice:
        print("It's a tie!")
        tie_count += 1
    elif player_choice == "rock" and computer_choice == "scissors":
        print("You won!")
        player_score += 1
    elif player_choice == "paper" and computer_choice == "rock":
        print("You won!")
        player_score += 1
    elif player_choice == "scissors" and computer_choice == "paper":
        print("You won!")
        player_score += 1
    else:
        print("Sorry, the computer wins this time.")
        computer_score += 1
    game_count += 1
    print("Your score:", player_score)
    print("Computer score:", computer_score)
    print("Games played:", game_count)
    play_again_choice = input("Play again? Input yes or no.").lower()
    while play_again_choice not in play_again_options:
        print("Please enter a valid choice.")
        play_again_choice = input("Play again? Input yes or no.").lower()
print("Thank you for playing. Final scores:")
print("Games played:", game_count)
print("Tie games:", tie_count)
print("Your score:", player_score)
print("Computer score:", computer_score)
print(f"Win percentage (total games include ties): {player_score/game_count:.1%}")
if game_count == tie_count:
    print(f"Win percentage (total games do not include ties): NA - all games were ties")
else:
    print(f"Win percentage (total games do not include ties): {player_score/(game_count-tie_count):.1%}")
