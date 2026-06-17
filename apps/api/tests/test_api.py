from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from tjg_api.db.models import Base
from tjg_api.domain.draw_history import DRAW_HISTORY
from tjg_api.main import create_app
from tjg_api.persistence.draw_repository import (
    DatabaseDrawHistoryRepository,
    persist_draw_history,
    seed_lottery_games,
)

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


def test_get_game_draws_returns_fixture_backed_history():
    response = client.get("/api/games/lotto649/draws")

    assert response.status_code == 200
    payload = response.json()
    assert [draw["drawNo"] for draw in payload] == ["113000002", "113000001"]
    assert payload[0] == {
        "gameCode": "lotto649",
        "drawNo": "113000002",
        "drawDate": "2024-01-05",
        "mainNumbers": [1, 6, 18, 29, 33, 47],
        "specialNumbers": [12],
        "source": "development-fixture",
    }


def test_get_game_draws_filters_by_draw_no_date_range_and_limit():
    response = client.get(
        "/api/games/lotto649/draws",
        params={
            "drawNo": "113000001",
            "dateFrom": "2024-01-01",
            "dateTo": "2024-01-03",
            "limit": 1,
        },
    )

    assert response.status_code == 200
    assert [draw["drawNo"] for draw in response.json()] == ["113000001"]


def test_get_game_draws_can_use_database_repository():
    db_client = TestClient(create_app(draw_history_repository=_database_repository()))

    response = db_client.get("/api/games/lotto649/draws")

    assert response.status_code == 200
    payload = response.json()
    assert [draw["drawNo"] for draw in payload] == ["113000002", "113000001"]
    assert payload[0]["source"] == "development-fixture"


def test_get_game_draws_returns_404_for_unknown_game():
    response = client.get("/api/games/unknown/draws")

    assert response.status_code == 404
    assert "Unsupported game code" in response.json()["detail"]


def test_get_game_draws_rejects_invalid_date_range():
    response = client.get(
        "/api/games/lotto649/draws",
        params={"dateFrom": "2024-01-06", "dateTo": "2024-01-01"},
    )

    assert response.status_code == 422
    assert "dateFrom" in response.json()["detail"]


def test_get_game_stats_returns_frequency_hot_cold_and_missing_periods():
    response = client.get("/api/games/lotto649/stats", params={"top": 3})

    assert response.status_code == 200
    payload = response.json()
    assert payload["gameCode"] == "lotto649"
    assert payload["drawCount"] == 2
    assert payload["dateFrom"] == "2024-01-02"
    assert payload["dateTo"] == "2024-01-05"
    assert payload["latestDrawNo"] == "113000002"
    assert "do not predict or guarantee" in payload["disclaimer"]

    main_pool = payload["pools"][0]
    assert main_pool["numberType"] == "main"
    assert [item["number"] for item in main_pool["hotNumbers"]] == [1, 6, 18]
    assert [item["number"] for item in main_pool["coldNumbers"]] == [2, 4, 5]
    assert main_pool["frequencies"][0] == {
        "number": 1,
        "hitCount": 1,
        "hitRate": 0.5,
        "missingPeriods": 0,
    }

    special_pool = payload["pools"][1]
    assert special_pool["numberType"] == "special"
    assert special_pool["hotNumbers"][0]["number"] == 12


def test_get_game_stats_can_use_database_repository():
    db_client = TestClient(create_app(draw_history_repository=_database_repository()))

    response = db_client.get("/api/games/lotto649/stats", params={"top": 3})

    assert response.status_code == 200
    payload = response.json()
    assert payload["drawCount"] == 2
    assert payload["latestDrawNo"] == "113000002"
    assert [item["number"] for item in payload["pools"][0]["hotNumbers"]] == [1, 6, 18]


def test_get_game_stats_returns_404_for_unknown_game():
    response = client.get("/api/games/unknown/stats")

    assert response.status_code == 404
    assert "Unsupported game code" in response.json()["detail"]


def test_get_game_stats_rejects_invalid_date_range():
    response = client.get(
        "/api/games/lotto649/stats",
        params={"dateFrom": "2024-01-06", "dateTo": "2024-01-01"},
    )

    assert response.status_code == 422
    assert "dateFrom" in response.json()["detail"]


def test_create_recommendations_returns_rule_based_recommendations():
    response = client.post(
        "/api/recommendations",
        json={
            "gameCode": "lotto649",
            "strategy": "balanced",
            "count": 2,
            "targetDrawNo": "113000003",
            "disclaimerAccepted": True,
        },
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["gameCode"] == "lotto649"
    assert payload["strategy"] == "balanced"
    assert payload["modelVersion"] == "rules-v0.1.0"
    assert payload["targetDrawNo"] == "113000003"
    assert "不保證中獎" in payload["disclaimer"]
    assert len(payload["recommendations"]) == 2
    assert payload["recommendations"][0] == {
        "mainNumbers": [1, 2, 4, 5, 6, 18],
        "specialNumbers": None,
        "score": 0.25,
        "explanation": [
            "balanced 策略混合近期高頻與低頻號碼，資料基礎為 2 期開獎。",
            "最新參考期別為 113000002，日期 2024-01-05。",
            "號碼已依 大樂透 遊戲規則驗證。",
        ],
    }


def test_create_recommendations_requires_disclaimer_acceptance():
    response = client.post(
        "/api/recommendations",
        json={
            "gameCode": "lotto649",
            "strategy": "balanced",
            "count": 1,
            "disclaimerAccepted": False,
        },
    )

    assert response.status_code == 422
    assert "disclaimerAccepted" in response.json()["detail"]


def test_create_recommendations_returns_404_for_unknown_game():
    response = client.post(
        "/api/recommendations",
        json={
            "gameCode": "unknown",
            "strategy": "balanced",
            "count": 1,
            "disclaimerAccepted": True,
        },
    )

    assert response.status_code == 404
    assert "Unsupported game code" in response.json()["detail"]


def test_create_recommendations_rejects_unsupported_strategy():
    response = client.post(
        "/api/recommendations",
        json={
            "gameCode": "lotto649",
            "strategy": "hot-only",
            "count": 1,
            "disclaimerAccepted": True,
        },
    )

    assert response.status_code == 422
    assert "Unsupported recommendation strategy" in response.json()["detail"]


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


def _database_repository() -> DatabaseDrawHistoryRepository:
    engine = create_engine(
        "sqlite+pysqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    session_factory = sessionmaker(bind=engine)

    with session_factory() as session:
        seed_lottery_games(session)
        persist_draw_history(session, DRAW_HISTORY)
        session.commit()

    return DatabaseDrawHistoryRepository(session_factory)
