# ChatGPT drafted the stock form and table routes using the class example.
# https://github.com/s2t2/my-first-app-fall-2026
import plotly.express as px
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

    # ChatGPT helped pass the Plotly chart to the report template.
    # Class example: https://github.com/s2t2/my-first-app-fall-2026/blob/main/app/stocks.py
    chart = px.line(prices, x="timestamp", y="adjusted_close", title=f"{symbol} Adjusted Close Price")
    chart_html = ""
    if chart is not None:
        chart.update_layout(template="plotly_white", height=360,
                            xaxis_title="Trading day", yaxis_title="Adjusted close (USD)")
        chart.update_yaxes(tickprefix="$", tickformat=",.2f")
        chart.update_traces(line_color="#176578", hovertemplate="%{x|%b %d, %Y}<br>$%{y:,.2f}<extra></extra>")
        chart_html = chart.to_html(full_html=False, include_plotlyjs="cdn")

    # Keep prices in date order. Only reverse the rows for the table.
    rows = prices.sort_values("timestamp", ascending=False).to_dict("records")
    return render_template("stock_report.html", symbol=symbol, rows=rows,
                           usd=format_usd, chart_html=chart_html)
