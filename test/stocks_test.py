# ChatGPT drafted these tests. The prices and credentials are fictional.
from unittest.mock import Mock
import pytest
import requests
from app.stocks import fetch_stocks_csv, read_prices
from web_app import create_app


def test_stock_form():
    client = create_app().test_client()
    assert 'href="/stocks"' in client.get("/").text
    assert 'name="symbol"' in client.get("/stocks").text


def test_stock_table(monkeypatch):
    client = create_app().test_client()
    monkeypatch.setenv("ALPHAVANTAGE_API_KEY", "test-only")
    reply = Mock()
    reply.text = "timestamp,adjusted_close\n2026-12-14,100\n2026-12-15,105"
    get = Mock(return_value=reply)
    monkeypatch.setattr(requests, "get", get)

    page = client.post("/stocks/report", data={"symbol": " ibm "})
    assert get.call_args.kwargs["params"]["symbol"] == "IBM"
    assert page.status_code == 200
    assert "IBM" in page.text
    assert "<table" in page.text
    assert page.text.index("$105.00</td>") < page.text.index("$100.00</td>")
    assert "test-only" not in page.text


def test_stock_chart(monkeypatch):
    client = create_app().test_client()
    prices = read_prices("timestamp,adjusted_close\n2026-12-15,105\n2026-12-14,100")
    monkeypatch.setattr("web_app.routes.stock_routes.fetch_stocks_csv", lambda symbol: prices)
    page = client.post("/stocks/report", data={"symbol": "IBM"})
    assert page.status_code == 200
    assert "Plotly.newPlot" in page.text
    assert "<table" in page.text


def test_invalid_symbol(monkeypatch):
    client = create_app().test_client()
    get = Mock()
    monkeypatch.setattr(requests, "get", get)
    page = client.post("/stocks/report", data={"symbol": "!!"}, follow_redirects=True)
    assert page.request.path == "/stocks"
    assert "Enter a ticker" in page.text
    get.assert_not_called()


def test_missing_key(monkeypatch):
    monkeypatch.delenv("ALPHAVANTAGE_API_KEY", raising=False)
    with pytest.raises(ValueError, match="API key"):
        fetch_stocks_csv("IBM")


def test_provider_message(monkeypatch):
    client = create_app().test_client()
    monkeypatch.setenv("ALPHAVANTAGE_API_KEY", "test-only")
    reply = Mock()
    reply.text = '{"Information":"Request limit reached"}'
    monkeypatch.setattr(requests, "get", Mock(return_value=reply))
    page = client.post("/stocks/report", data={"symbol": "IBM"}, follow_redirects=True)
    assert "No prices returned" in page.text
    assert "test-only" not in page.text


def test_timeout(monkeypatch):
    client = create_app().test_client()
    monkeypatch.setenv("ALPHAVANTAGE_API_KEY", "test-only")
    monkeypatch.setattr(requests, "get", Mock(side_effect=requests.Timeout("test-only")))
    page = client.post("/stocks/report", data={"symbol": "IBM"}, follow_redirects=True)
    assert "Could not reach" in page.text
    assert "test-only" not in page.text


def test_date_order():
    prices = read_prices("timestamp,adjusted_close\n2026-12-15,105\n2026-12-14,100")
    assert list(prices["adjusted_close"]) == [100, 105]
