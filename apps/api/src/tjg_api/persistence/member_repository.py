from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Any
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from tjg_api.db.models import LotteryGameModel, RecommendationRecordModel, UserModel
from tjg_api.domain.auth import (
    AuthError,
    hash_password,
    normalize_display_name,
    normalize_email,
    validate_role,
    verify_password,
)
from tjg_api.domain.recommendations import RecommendationBatch
from tjg_api.persistence.draw_repository import seed_lottery_games


class MemberPersistenceError(ValueError):
    """Raised when member data cannot be persisted or queried safely."""


@dataclass(frozen=True)
class AuthenticatedUser:
    id: UUID
    email: str
    display_name: str | None
    role: str
    is_email_verified: bool
    is_active: bool
    created_at: datetime


@dataclass(frozen=True)
class SavedRecommendationRecord:
    id: UUID
    game_code: str
    target_draw_no: str | None
    strategy: str
    model_version: str
    main_numbers: tuple[int, ...]
    special_numbers: tuple[int, ...] | None
    score: float
    explanation: tuple[str, ...]
    disclaimer: str
    disclaimer_accepted: bool
    created_at: datetime


def register_member(
    session: Session,
    *,
    email: str,
    password: str,
    display_name: str | None,
    age_confirmed: bool,
    terms_accepted: bool,
) -> AuthenticatedUser:
    if not age_confirmed:
        raise MemberPersistenceError("ageConfirmed must be true.")
    if not terms_accepted:
        raise MemberPersistenceError("termsAccepted must be true.")

    normalized_email = normalize_email(email)
    if get_user_model_by_email(session, normalized_email) is not None:
        raise MemberPersistenceError("A member with this email already exists.")

    now = datetime.now(UTC)
    user = UserModel(
        email=normalized_email,
        password_hash=hash_password(password),
        display_name=normalize_display_name(display_name),
        role="member",
        is_email_verified=False,
        is_active=True,
        age_confirmed_at=now,
        terms_accepted_at=now,
        created_at=now,
        updated_at=now,
    )
    session.add(user)
    session.flush()
    return _user_to_authenticated(user)


def authenticate_member(
    session: Session,
    *,
    email: str,
    password: str,
) -> AuthenticatedUser:
    user = get_user_model_by_email(session, normalize_email(email))
    if user is None or not user.is_active:
        raise AuthError("Invalid email or password.")
    if not verify_password(password, user.password_hash):
        raise AuthError("Invalid email or password.")
    return _user_to_authenticated(user)


def get_user_model_by_email(session: Session, email: str) -> UserModel | None:
    return session.scalar(select(UserModel).where(UserModel.email == email))


def get_user_by_id(session: Session, user_id: UUID) -> AuthenticatedUser:
    user = session.get(UserModel, user_id)
    if user is None or not user.is_active:
        raise AuthError("Invalid or expired bearer token.")
    return _user_to_authenticated(user)


def save_recommendation_batch(
    session: Session,
    *,
    user_id: UUID,
    batch: RecommendationBatch,
    disclaimer_accepted: bool,
) -> list[SavedRecommendationRecord]:
    user = session.get(UserModel, user_id)
    if user is None or not user.is_active:
        raise AuthError("Invalid or expired bearer token.")
    if not disclaimer_accepted:
        raise MemberPersistenceError("disclaimerAccepted must be true.")

    seed_lottery_games(session)
    game = session.scalar(
        select(LotteryGameModel).where(LotteryGameModel.code == batch.game_code)
    )
    if game is None:
        raise MemberPersistenceError(f"Game not found: {batch.game_code}.")

    created_records: list[RecommendationRecordModel] = []
    for recommendation in batch.recommendations:
        model = RecommendationRecordModel(
            user_id=user.id,
            game_id=game.id,
            target_draw_no=batch.target_draw_no,
            strategy=batch.strategy,
            model_version=batch.model_version,
            numbers={
                "mainNumbers": list(recommendation.main_numbers),
                "specialNumbers": (
                    list(recommendation.special_numbers)
                    if recommendation.special_numbers is not None
                    else None
                ),
            },
            explanation=list(recommendation.explanation),
            score=recommendation.score,
            feature_snapshot={
                "source": "rule-based",
                "modelVersion": batch.model_version,
                "strategy": batch.strategy,
            },
            disclaimer=batch.disclaimer,
            disclaimer_accepted=True,
        )
        session.add(model)
        created_records.append(model)

    session.flush()
    for model in created_records:
        model.game = game
    return [_record_to_saved(model) for model in created_records]


def list_recommendation_records(
    session: Session,
    *,
    user_id: UUID,
    limit: int = 20,
) -> list[SavedRecommendationRecord]:
    if limit < 1:
        raise MemberPersistenceError("limit must be at least 1.")

    statement = (
        select(RecommendationRecordModel)
        .where(RecommendationRecordModel.user_id == user_id)
        .options(selectinload(RecommendationRecordModel.game))
        .order_by(
            RecommendationRecordModel.created_at.desc(),
            RecommendationRecordModel.id.desc(),
        )
        .limit(limit)
    )
    return [_record_to_saved(model) for model in session.scalars(statement).all()]


def user_has_role(user: AuthenticatedUser, allowed_roles: Sequence[str]) -> bool:
    normalized_allowed = {validate_role(role) for role in allowed_roles}
    return user.role in normalized_allowed


def _user_to_authenticated(user: UserModel) -> AuthenticatedUser:
    return AuthenticatedUser(
        id=user.id,
        email=user.email,
        display_name=user.display_name,
        role=user.role,
        is_email_verified=user.is_email_verified,
        is_active=user.is_active,
        created_at=user.created_at,
    )


def _record_to_saved(model: RecommendationRecordModel) -> SavedRecommendationRecord:
    numbers = _expect_mapping(model.numbers, "numbers")
    main_numbers = _numbers_from_json(numbers.get("mainNumbers"), "mainNumbers")
    raw_special = numbers.get("specialNumbers")
    special_numbers = (
        None if raw_special is None else _numbers_from_json(raw_special, "specialNumbers")
    )
    explanation = tuple(str(item) for item in _expect_list(model.explanation, "explanation"))
    return SavedRecommendationRecord(
        id=model.id,
        game_code=model.game.code,
        target_draw_no=model.target_draw_no,
        strategy=model.strategy,
        model_version=model.model_version,
        main_numbers=main_numbers,
        special_numbers=special_numbers,
        score=model.score,
        explanation=explanation,
        disclaimer=model.disclaimer,
        disclaimer_accepted=model.disclaimer_accepted,
        created_at=model.created_at,
    )


def _numbers_from_json(raw_value: object, field_name: str) -> tuple[int, ...]:
    return tuple(int(value) for value in _expect_list(raw_value, field_name))


def _expect_list(raw_value: object, field_name: str) -> list[Any]:
    if not isinstance(raw_value, list):
        raise MemberPersistenceError(f"{field_name} must be a list.")
    return raw_value


def _expect_mapping(raw_value: object, field_name: str) -> dict[str, object]:
    if not isinstance(raw_value, dict):
        raise MemberPersistenceError(f"{field_name} must be an object.")
    return raw_value
