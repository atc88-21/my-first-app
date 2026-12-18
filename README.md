# my-first-app

Play Rock, Paper, Scissors or look up a stock's daily adjusted closing prices. Both features run in the browser and in the terminal.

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

From the project folder, activate the environment and install the packages.

```sh
conda activate my-first-app-env
python -m pip install -r requirements.txt
```

## Stock data

Live stock reports use Alpha Vantage. The key needs access to `TIME_SERIES_DAILY_ADJUSTED`.
The game and automated tests work without a key.

For live prices, add this line to a file named `.env` in the same folder as `requirements.txt`.
Replace the placeholder with your key and keep the file out of Git.

```text
ALPHAVANTAGE_API_KEY=YOUR_KEY_HERE
```

## Run the website

```sh
python -m flask --app web_app run --port 5050
```

Open [the home page](http://127.0.0.1:5050) while the server is running.

- Choose **Play a round**, select a move and click **Play** to see who won.
- Choose **Stock dashboard**, enter a ticker like `IBM` and click **Get prices**. Hover over the line to see a price for a given day. The most recent price appears at the top of the table and at the right end of the chart.

Press Control+C in the terminal to stop the server.

See [DEPLOYING.md](DEPLOYING.md) for the Render setup.

## Play in the terminal

```sh
python -m app.rps
```

Enter rock, paper or scissors. Type yes to play another round or no to see the final scores.
To change the name in the greeting on a Mac, run `export PLAYER_NAME="Sam"` before starting the game.

## Check a stock in the terminal

```sh
python -m app.stocks
```

Enter a ticker when prompted. The report shows up to ten recent trading days and the latest adjusted close.

## Run the tests

```sh
python -m pytest
```

The tests cover the three ways to win, the three ways to lose and the three ties.
A fourth test checks that the computer picks a valid move.
The web tests check the home page, game, stock form, price table, chart and error messages.
The stock tests use sample data so they don't use up API requests.
GitHub Actions runs the tests on pushes and pull requests. Results appear under Actions.

## Sources and AI Assistance

I adapted my original Rock, Paper, Scissors game from Mod A.

ChatGPT drafted the Flask routes, HTML templates, stock data functions, chart integration, web and stock tests, and deployment notes. I added the stock symbol to the chart title and tested the app locally.

I used the [Web App exercise](https://github.com/prof-rossetti/intro-to-python/blob/main/exercises/web-app-2023/README.md) as a guide.

I used ChatGPT to help convert my Google Colab code into a local
Python file, refactor the game logic into functions, write automated
tests, configure GitHub Actions, troubleshoot terminal errors and
prepare this README.

I also referenced the course example:
https://github.com/s2t2/my-first-app-fall-2026
