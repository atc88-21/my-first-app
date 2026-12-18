# ChatGPT wrote these tests for the web form and results page.
from web_app import create_app


def test_dropdown():
    client = create_app().test_client()
    page = client.get("/rps")
    assert page.status_code == 200
    assert b'<select' in page.data
    for choice in ["rock", "paper", "scissors"]:
        assert f'value="{choice}"' in page.text


def test_invalid_move():
    client = create_app().test_client()
    page = client.post("/rps/results", data={"choice": "shoe"}, follow_redirects=True)
    assert page.request.path == "/rps"
    assert "Choose rock, paper or scissors." in page.text


def test_rock_beats_scissors(monkeypatch):
    # Give the computer a fixed move so we know who should win.
    monkeypatch.setattr("web_app.routes.rps_routes.generate_random_choice", lambda: "scissors")
    client = create_app().test_client()
    page = client.post("/rps/results", data={"choice": "rock"})
    assert page.status_code == 200
    assert "USER WINS" in page.text
    assert "rock" in page.text
    assert "scissors" in page.text
