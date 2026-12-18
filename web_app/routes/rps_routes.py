# ChatGPT drafted the form route, input check and page setup.
# Class reference: https://github.com/s2t2/my-first-app-fall-2026
from flask import Blueprint, flash, redirect, render_template, request, url_for
from app.rps import choices, determine_winner, generate_random_choice

rps_routes = Blueprint("rps", __name__)


@rps_routes.route("/rps")
def game():
    return render_template("game.html", choices=choices)


@rps_routes.route("/rps/results", methods=["POST"])
def results():
    player_choice = request.form.get("choice", "").strip().lower()
    if player_choice not in choices:
        flash("Choose rock, paper or scissors.")
        return redirect(url_for("rps.game"))

    # ChatGPT helped connect the form to the original game functions.
    computer_choice = generate_random_choice()
    winner = determine_winner(player_choice, computer_choice)

    return render_template("result.html", player=player_choice,
                           computer=computer_choice, winner=winner)
