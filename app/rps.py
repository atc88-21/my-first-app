# I asked ChatGPT to extract my Mod A code from Google Colab into this .py file and adapt the player name lookup to run locally.

# ChatGPT helped separate the computer's choice and the winner logic into functions and add the main conditional.
# Course example: https://s2t2.github.io/quality-control-workshop-2024/exercises/codebase-cleanup/exercise.html

import os
import random

PLAYER_NAME = os.getenv("PLAYER_NAME", "Anthony")

choices = ["rock", "paper", "scissors"]


def generate_random_choice():
    return random.choice(choices)


def determine_winner(player_choice, computer_choice):
    """
    Compare two valid moves (rock, paper or scissors).
    Return USER WINS, COMPUTER WINS or TIE GAME from the player's perspective.
    """
    if player_choice == computer_choice:
        return "TIE GAME"
    elif player_choice == "rock" and computer_choice == "scissors":
        return "USER WINS"
    elif player_choice == "paper" and computer_choice == "rock":
        return "USER WINS"
    elif player_choice == "scissors" and computer_choice == "paper":
        return "USER WINS"
    else:
        return "COMPUTER WINS"


# This way I can test the functions without having to play a game.
if __name__ == "__main__":
    print(f"Welcome {PLAYER_NAME}, to our Rock Paper Scissors Game!")

    play_again_options = ["yes","no"]
    play_again_choice = "yes"
    player_score = 0
    computer_score = 0
    tie_count = 0
    game_count = 0

    while play_again_choice == "yes":
        player_choice = input("Input your choice: rock, paper, or scissors.").lower()
        while player_choice not in choices:
            print("Please enter a valid game choice.")
            player_choice = input("Input your choice: rock, paper, or scissors.").lower()
        print(f"User choice: {player_choice.title()}")
        computer_choice = generate_random_choice()
        print(f"Computer choice: {computer_choice.title()}")
        winner = determine_winner(player_choice, computer_choice)

        if winner == "TIE GAME":
            print("It's a tie!")
            tie_count += 1
        elif winner == "USER WINS":
            print("You won!")
            player_score += 1
        else:
            print("Sorry, the computer wins this time.")
            computer_score += 1
        game_count += 1
        print("Your score:", player_score)
        print("Computer score:", computer_score)
        print("Tie games:", tie_count)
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
