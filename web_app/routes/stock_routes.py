# ChatGPT drafted the stock form and table routes using the class example.
# https://github.com/s2t2/my-first-app-fall-2026
from flask import Blueprint, flash, redirect, render_template, request, url_for

from app.stocks import fetch_stocks_csv, format_usd

stock_routes = Blueprint("stocks", __name__)


@stock_routes.route("/stocks")
def form():
    return render_template("stocks.html")


@stock_routes.route("/stocks/report", methods=["POST"])
def report():
    symbol = request.form.get("symbol", "").strip().upper()
    try:
        prices = fetch_stocks_csv(symbol)
    except ValueError as error:
        flash(str(error))
        return redirect(url_for("stocks.form"))

    # Keep prices in date order. Only reverse the rows for the table.
    rows = prices.sort_values("timestamp", ascending=False).to_dict("records")
    return render_template("stock_report.html", symbol=symbol, rows=rows, usd=format_usd)
