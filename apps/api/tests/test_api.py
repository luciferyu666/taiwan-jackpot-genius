from fastapi.testclient import TestClient

from tjg_api.main import create_app


client = TestClient(create_app())


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_get_games_returns_mvp_rules():
    response = client.get("/api/games")

    assert response.status_code == 200
    games = response.json()
    assert [game["code"] for game in games] == [
        "daily-cash",
        "lotto649",
        "super-lotto638",
    ]
    assert games[0]["mainPool"]["maxValue"] == 39


def test_get_game_returns_rule_metadata():
    response = client.get("/api/games/super-lotto638")

    assert response.status_code == 200
    payload = response.json()
    assert payload["name"] == "威力彩"
    assert payload["mainPool"]["pickCount"] == 6
    assert payload["specialPool"]["numberType"] == "second_area"
    assert payload["playerSelectedNumberTypes"] == ["main", "second_area"]


def test_get_unknown_game_returns_404():
    response = client.get("/api/games/unknown")

    assert response.status_code == 404
    assert "Unsupported game code" in response.json()["detail"]


def test_validate_selection_accepts_daily_cash_numbers():
    response = client.post(
        "/api/games/daily-cash/validate-selection",
        json={"mainNumbers": [39, 1, 12, 5, 20]},
    )

    assert response.status_code == 200
    assert response.json() == {
        "valid": True,
        "gameCode": "daily-cash",
        "mainNumbers": [1, 5, 12, 20, 39],
        "specialNumbers": None,
    }


def test_validate_selection_rejects_out_of_range_number():
    response = client.post(
        "/api/games/daily-cash/validate-selection",
        json={"mainNumbers": [1, 2, 3, 4, 40]},
    )

    assert response.status_code == 422
    assert "outside 1-39" in response.json()["detail"]


def test_validate_selection_requires_super_lotto_second_area():
    response = client.post(
        "/api/games/super-lotto638/validate-selection",
        json={"mainNumbers": [1, 2, 3, 4, 5, 6]},
    )

    assert response.status_code == 422
    assert "requires 第二區" in response.json()["detail"]

