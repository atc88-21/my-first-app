# my-first-app
Rock, Paper, Scissors app

## Setup

Install Git and Anaconda. If you need a copy of the project, run these commands from the folder where you keep your projects.

```sh
git clone https://github.com/atc88-21/my-first-app.git
cd my-first-app
```

Create the environment once.

```sh
conda create -n my-first-app-env python=3.11
```

From the project folder, activate the environment and install pytest.

```sh
conda activate my-first-app-env
python -m pip install -r requirements.txt
```

## Play

```sh
python -m app.rps
```

Enter rock, paper or scissors. Type yes to play another round or no to see the final scores.
To change the name in the greeting on a Mac, run `export PLAYER_NAME="Sam"` before starting the game.

## Run the tests

```sh
python -m pytest
```

The tests cover the three ways to win, the three ways to lose and the three ties.
A fourth test checks that the computer picks a valid move.
GitHub Actions runs the tests on pushes and pull requests. Results appear under Actions.

## Sources

The game started as my Mod A Rock, Paper, Scissors project.
I used the [course example](https://github.com/s2t2/my-first-app-fall-2026).
ChatGPT helped move the game from Colab, separate the rules from the prompts,
and draft the tests, GitHub Actions workflow and README.
