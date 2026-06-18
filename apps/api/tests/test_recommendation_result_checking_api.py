from __future__ import annotations

from datetime import date
from uuid import UUID

from fastapi.testclient import TestClient
from sqlalchemy import create_engine, func, select
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from tjg_api.db.models import (
    Base,
    LotteryDrawModel,
    LotteryGameModel,
    RecommendationRecordModel,
    RecommendationResultModel,
    UserModel,
)
from tjg_api.domain.auth import create_access_token
from tjg_api.domain.draw_history import LotteryDraw
from tjg_api.main import create_app
from tjg_api.persistence.draw_repository import persist_draw_history, seed_lottery_games

AUTH_SECRET = "test-auth-secret"


def test_check_recommendation_requires_authentication():
    client, session_factory = _client_and_session_factory()
    recommendation_id, draw_id = _seed_owned_lotto_recommendation(session_factory)

    response = client.post(
        f"/api/recommendations/{recommendation_id}/check",
        json={"drawId": str(draw_id), "gameCode": "lotto649"},
    )

    assert response.status_code == 401
    assert "Authorization bearer token is required" in response.json()["detail"]
    assert _result_count(session_factory) == 0


def test_member_can_check_own_recommendation_and_response_matches_contract():
    client, session_factory = _client_and_session_factory()
    user_id, token = _seed_user(session_factory, email="owner@example.test")
    recommendation_id, draw_id = _seed_lotto_recommendation_for_user(
        session_factory,
        user_id=user_id,
    )

    response = client.post(
        f"/api/recommendations/{recommendation_id}/check",
        headers=_auth_header(token),
        json={"drawId": str(draw_id), "gameCode": "lotto649"},
    )

    assert response.status_code == 201
    body = response.json()
    assert body["recommendationId"] == str(recommendation_id)
    assert body["drawId"] == str(draw_id)
    assert body["gameCode"] == "lotto649"
    assert body["mainHitCount"] == 5
    assert body["specialHitCount"] == 1
    assert body["specialHit"] is True
    assert body["secondAreaHit"] is False
    assert body["prizeTier"] == "lotto649-2"
    assert body["isWinning"] is True
    assert body["matchedMainNumbers"] == [1, 2, 3, 4, 5]
    assert body["matchedSpecialNumbers"] == [7]
    assert body["resultSource"] == "test-fixture"
    assert body["modelVersion"] == "rules-v0.1.0"
    assert body["validationWarnings"] == []
    assert "checkedAt" in body
    assert "createdAt" in body
    assert "userId" not in body
    assert "email" not in body
    assert _result_count(session_factory) == 1


def test_member_cannot_check_another_members_recommendation_without_enumeration():
    client, session_factory = _client_and_session_factory()
    _, user_a_token = _seed_user(session_factory, email="a@example.test")
    user_b_id, _ = _seed_user(session_factory, email="b@example.test")
    recommendation_id, draw_id = _seed_lotto_recommendation_for_user(
        session_factory,
        user_id=user_b_id,
    )

    response = client.post(
        f"/api/recommendations/{recommendation_id}/check",
        headers=_auth_header(user_a_token),
        json={"drawId": str(draw_id), "gameCode": "lotto649"},
    )

    assert response.status_code == 404
    detail = response.json()["detail"]
    assert detail == "Recommendation not found."
    assert str(recommendation_id) not in detail
    assert "lotto649" not in detail
    assert "rules-v0.1.0" not in detail
    assert _result_count(session_factory) == 0


def test_member_cannot_read_another_members_result_endpoint_remains_deferred():
    client, session_factory = _client_and_session_factory()
    _, user_a_token = _seed_user(session_factory, email="reader-a@example.test")
    user_b_id, _ = _seed_user(session_factory, email="reader-b@example.test")
    recommendation_id, _ = _seed_lotto_recommendation_for_user(
        session_factory,
        user_id=user_b_id,
    )

    response = client.get(
        f"/api/recommendations/{recommendation_id}/result",
        headers=_auth_header(user_a_token),
    )

    assert response.status_code in {404, 405}
    assert str(recommendation_id) not in response.text
    assert "reader-b@example.test" not in response.text


def test_operator_role_cannot_check_member_result():
    client, session_factory = _client_and_session_factory()
    user_id, token = _seed_user(
        session_factory,
        email="operator@example.test",
        role="operator",
    )
    recommendation_id, draw_id = _seed_lotto_recommendation_for_user(
        session_factory,
        user_id=user_id,
    )

    response = client.post(
        f"/api/recommendations/{recommendation_id}/check",
        headers=_auth_header(token),
        json={"drawId": str(draw_id), "gameCode": "lotto649"},
    )

    assert response.status_code == 403
    assert "Current role cannot check recommendation results" in response.json()["detail"]
    assert _result_count(session_factory) == 0


def test_check_rejects_wrong_game_draw_without_persisting():
    client, session_factory = _client_and_session_factory()
    user_id, token = _seed_user(session_factory, email="wrong-game@example.test")
    recommendation_id, _ = _seed_lotto_recommendation_for_user(
        session_factory,
        user_id=user_id,
    )
    wrong_game_draw_id = _seed_draw(
        session_factory,
        LotteryDraw(
            game_code="daily-cash",
            draw_no="113009901",
            draw_date=date(2026, 6, 17),
            main_numbers=(1, 2, 3, 4, 5),
            special_numbers=None,
            source="test-fixture",
        ),
    )

    response = client.post(
        f"/api/recommendations/{recommendation_id}/check",
        headers=_auth_header(token),
        json={"drawId": str(wrong_game_draw_id)},
    )

    assert response.status_code == 422
    assert "does not match recommendation game" in response.json()["detail"]
    assert _result_count(session_factory) == 0


def test_check_rejects_unsupported_game_code_before_persisting():
    client, session_factory = _client_and_session_factory()
    user_id, token = _seed_user(session_factory, email="bad-game@example.test")
    recommendation_id, draw_id = _seed_lotto_recommendation_for_user(
        session_factory,
        user_id=user_id,
    )

    response = client.post(
        f"/api/recommendations/{recommendation_id}/check",
        headers=_auth_header(token),
        json={"drawId": str(draw_id), "gameCode": "unsupported-game"},
    )

    assert response.status_code == 400
    assert "Unsupported game code" in response.json()["detail"]
    assert _result_count(session_factory) == 0


def test_check_rejects_number_override_payload_without_echoing_numbers():
    client, session_factory = _client_and_session_factory()
    user_id, token = _seed_user(session_factory, email="override@example.test")
    recommendation_id, draw_id = _seed_lotto_recommendation_for_user(
        session_factory,
        user_id=user_id,
    )

    response = client.post(
        f"/api/recommendations/{recommendation_id}/check",
        headers=_auth_header(token),
        json={
            "drawId": str(draw_id),
            "mainNumbers": [1, 2, 3, 4, 5, 6],
        },
    )

    assert response.status_code == 400
    assert "Request body cannot override saved recommendation fields" in response.json()[
        "detail"
    ]
    assert "1, 2, 3" not in response.text
    assert _result_count(session_factory) == 0


def test_check_rejects_future_draw_without_persisting():
    client, session_factory = _client_and_session_factory()
    user_id, token = _seed_user(session_factory, email="future@example.test")
    draw = LotteryDraw(
        game_code="daily-cash",
        draw_no="999999999",
        draw_date=date(2999, 1, 1),
        main_numbers=(1, 2, 3, 4, 5),
        special_numbers=None,
        source="test-fixture",
    )
    recommendation_id, draw_id = _seed_recommendation_for_user(
        session_factory,
        user_id=user_id,
        draw=draw,
        main_numbers=(1, 2, 3, 4, 5),
        special_numbers=None,
    )

    response = client.post(
        f"/api/recommendations/{recommendation_id}/check",
        headers=_auth_header(token),
        json={"drawId": str(draw_id), "gameCode": "daily-cash"},
    )

    assert response.status_code == 422
    assert "Future draws cannot be checked" in response.json()["detail"]
    assert _result_count(session_factory) == 0


def test_duplicate_recommendation_draw_result_returns_conflict():
    client, session_factory = _client_and_session_factory()
    user_id, token = _seed_user(session_factory, email="duplicate@example.test")
    recommendation_id, draw_id = _seed_lotto_recommendation_for_user(
        session_factory,
        user_id=user_id,
    )

    first = client.post(
        f"/api/recommendations/{recommendation_id}/check",
        headers=_auth_header(token),
        json={"drawId": str(draw_id), "gameCode": "lotto649"},
    )
    second = client.post(
        f"/api/recommendations/{recommendation_id}/check",
        headers=_auth_header(token),
        json={"drawId": str(draw_id), "gameCode": "lotto649"},
    )

    assert first.status_code == 201
    assert second.status_code == 409
    assert "already exists" in second.json()["detail"]
    assert _result_count(session_factory) == 1


def test_batch_checking_endpoint_remains_unavailable():
    client, _ = _client_and_session_factory()

    response = client.post(
        "/api/recommendations/check",
        json={"recommendationIds": []},
    )

    assert response.status_code in {404, 405}


def test_check_uses_provided_session_without_production_database_dependency(
    monkeypatch,
):
    monkeypatch.setenv(
        "DATABASE_URL",
        "postgresql+psycopg://forbidden:forbidden@production.invalid/tjg",
    )
    client, session_factory = _client_and_session_factory()
    user_id, token = _seed_user(session_factory, email="local-only@example.test")
    recommendation_id, draw_id = _seed_lotto_recommendation_for_user(
        session_factory,
        user_id=user_id,
    )

    response = client.post(
        f"/api/recommendations/{recommendation_id}/check",
        headers=_auth_header(token),
        json={"drawId": str(draw_id), "gameCode": "lotto649"},
    )

    assert response.status_code == 201
    assert response.json()["recommendationId"] == str(recommendation_id)


def _client_and_session_factory() -> tuple[TestClient, sessionmaker[Session]]:
    engine = create_engine(
        "sqlite+pysqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    session_factory = sessionmaker(bind=engine)
    return (
        TestClient(
            create_app(
                session_factory=session_factory,
                auth_token_secret=AUTH_SECRET,
            )
        ),
        session_factory,
    )


def _seed_user(
    session_factory: sessionmaker[Session],
    *,
    email: str,
    role: str = "member",
) -> tuple[UUID, str]:
    with session_factory() as session:
        user = UserModel(
            email=email,
            password_hash="test-only-password-hash",
            role=role,
        )
        session.add(user)
        session.commit()
        user_id = user.id
    return (
        user_id,
        create_access_token(user_id=user_id, role=role, secret=AUTH_SECRET),
    )


def _seed_owned_lotto_recommendation(
    session_factory: sessionmaker[Session],
) -> tuple[UUID, UUID]:
    user_id, _ = _seed_user(session_factory, email="unauthenticated@example.test")
    return _seed_lotto_recommendation_for_user(session_factory, user_id=user_id)


def _seed_lotto_recommendation_for_user(
    session_factory: sessionmaker[Session],
    *,
    user_id: UUID,
) -> tuple[UUID, UUID]:
    return _seed_recommendation_for_user(
        session_factory,
        user_id=user_id,
        draw=LotteryDraw(
            game_code="lotto649",
            draw_no=f"113{str(user_id.int)[-6:]}",
            draw_date=date(2026, 6, 17),
            main_numbers=(1, 2, 3, 4, 5, 6),
            special_numbers=(7,),
            source="test-fixture",
        ),
        main_numbers=(1, 2, 3, 4, 5, 7),
        special_numbers=None,
    )


def _seed_recommendation_for_user(
    session_factory: sessionmaker[Session],
    *,
    user_id: UUID,
    draw: LotteryDraw,
    main_numbers: tuple[int, ...],
    special_numbers: tuple[int, ...] | None,
) -> tuple[UUID, UUID]:
    with session_factory() as session:
        seed_lottery_games(session)
        persist_draw_history(session, [draw])
        game = session.scalar(
            select(LotteryGameModel).where(LotteryGameModel.code == draw.game_code)
        )
        draw_model = session.scalar(
            select(LotteryDrawModel)
            .join(LotteryDrawModel.game)
            .where(
                LotteryGameModel.code == draw.game_code,
                LotteryDrawModel.draw_no == draw.draw_no,
            )
        )
        user = session.get(UserModel, user_id)
        assert game is not None
        assert draw_model is not None
        assert user is not None
        recommendation = RecommendationRecordModel(
            user=user,
            game=game,
            target_draw_no=draw.draw_no,
            strategy="balanced",
            model_version="rules-v0.1.0",
            numbers={
                "mainNumbers": list(main_numbers),
                "specialNumbers": (
                    list(special_numbers) if special_numbers is not None else None
                ),
            },
            explanation=["test fixture recommendation"],
            score=0.5,
            feature_snapshot={"source": "test"},
            disclaimer="推薦號碼僅供娛樂與資料分析參考，不保證中獎。",
            disclaimer_accepted=True,
        )
        session.add(recommendation)
        session.commit()
        return recommendation.id, draw_model.id


def _seed_draw(
    session_factory: sessionmaker[Session],
    draw: LotteryDraw,
) -> UUID:
    with session_factory() as session:
        seed_lottery_games(session)
        persist_draw_history(session, [draw])
        draw_model = session.scalar(
            select(LotteryDrawModel)
            .join(LotteryDrawModel.game)
            .where(
                LotteryGameModel.code == draw.game_code,
                LotteryDrawModel.draw_no == draw.draw_no,
            )
        )
        assert draw_model is not None
        session.commit()
        return draw_model.id


def _result_count(session_factory: sessionmaker[Session]) -> int:
    with session_factory() as session:
        return session.scalar(select(func.count(RecommendationResultModel.id))) or 0


def _auth_header(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}
