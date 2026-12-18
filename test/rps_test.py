# ChatGPT helped write these tests for the different ways a round can end.
from app.rps import determine_winner, generate_random_choice


def test_player_wins():
    assert determine_winner("rock", "scissors") == "USER WINS"
    assert determine_winner("paper", "rock") == "USER WINS"
    assert determine_winner("scissors", "paper") == "USER WINS"


def test_computer_wins():
    assert determine_winner("rock", "paper") == "COMPUTER WINS"
    assert determine_winner("paper", "scissors") == "COMPUTER WINS"
    assert determine_winner("scissors", "rock") == "COMPUTER WINS"


def test_ties():
    assert determine_winner("rock", "rock") == "TIE GAME"
    assert determine_winner("paper", "paper") == "TIE GAME"
    assert determine_winner("scissors", "scissors") == "TIE GAME"


def test_computer_choice():
    assert generate_random_choice() in ["rock", "paper", "scissors"]
