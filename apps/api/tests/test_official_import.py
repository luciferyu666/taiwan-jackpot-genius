import hashlib
import json
from datetime import date
from pathlib import Path

import pytest
from sqlalchemy import create_engine, func, select
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from tjg_api.cli.import_official_draws import main as import_official_draws_main
from tjg_api.db.models import Base, LotteryDrawModel
from tjg_api.domain.official_import import (
    OFFICIAL_DRAW_FORMAT,
    import_official_draw_csv_text,
)
from tjg_api.persistence.draw_repository import list_persisted_draws, persist_draw_history

FIXTURE_PATH = Path(__file__).parent / "fixtures" / "official-lottery-sample.csv"


def test_import_official_csv_normalizes_supported_games_and_roc_dates():
    csv_text = FIXTURE_PATH.read_text(encoding="utf-8")
    report = import_official_draw_csv_text(
        csv_text,
        source_id="taiwanlottery-result-download",
    )

    assert report.source_id == "taiwanlottery-result-download"
    assert report.format_version == "taiwan-lottery-official-draws-v1"
    assert report.source_checksum == hashlib.sha256(csv_text.encode("utf-8")).hexdigest()
    assert report.total_rows == 4
    assert report.accepted_count == 3
    assert report.rejected_count == 1
    assert [row.row_number for row in report.accepted_rows] == [2, 3, 4]
    assert report.rejected_rows[0].row_number == 5
    assert "outside 1-39" in report.rejected_rows[0].reason
    assert report.quality_report.total_rows == 4
    assert report.quality_report.accepted_rows == 3
    assert report.quality_report.rejected_rows == 1
    assert "missing-period continuity" in report.quality_report.deferred_checks

    draws_by_game = {draw.game_code: draw for draw in report.accepted_draws}
    assert draws_by_game["lotto649"].draw_date == date(2024, 1, 9)
    assert draws_by_game["lotto649"].main_numbers == (3, 8, 14, 22, 31, 44)
    assert draws_by_game["lotto649"].special_numbers == (7,)
    assert draws_by_game["super-lotto638"].special_numbers == (6,)
    assert draws_by_game["daily-cash"].draw_date == date(2024, 1, 6)


def test_import_official_csv_reports_duplicate_game_draw_without_silent_drop():
    csv_text = "\n".join(
        [
            "遊戲名稱,期別,開獎日期,獎號1,獎號2,獎號3,獎號4,獎號5,獎號6,特別號,第二區",
            "大樂透,113000003,113/01/09,3,8,14,22,31,44,7,",
            "大樂透,113000003,113/01/12,4,9,15,23,32,45,8,",
        ]
    )

    report = import_official_draw_csv_text(csv_text, source_id="test-source")

    assert report.accepted_count == 1
    assert report.rejected_count == 1
    assert report.rejected_rows[0].row_number == 3
    assert "duplicate game/drawNo" in report.rejected_rows[0].reason
    assert report.quality_report.duplicate_rows == 1


def test_import_official_csv_rejects_invalid_source_checksum():
    with pytest.raises(ValueError, match="source_checksum must be a SHA-256 hex digest"):
        import_official_draw_csv_text(
            FIXTURE_PATH.read_text(encoding="utf-8"),
            source_id="taiwanlottery-result-download",
            source_checksum="not-a-sha256",
        )


def test_import_official_csv_cleans_full_width_headers_values_and_official_metadata():
    csv_text = "\n".join(
        [
            "\ufeff 遊戲 名稱 , 第 期別 , 開獎 日期 , 銷售總額 , 銷售注數 , 總獎金 , "
            "獎 號１,獎號２,獎號３,獎號４,獎號５,獎號６,特別號",
            " 大樂透 , 第１１３０００００５期 , 民國１１３年１月１２日 , "
            '"1,234,567","89,000","12,345,678",０３,０８,１４,２２,３１,４４,０７',
        ]
    )

    report = import_official_draw_csv_text(csv_text, source_id="  taiwanlottery-result-download  ")

    assert report.source_id == "taiwanlottery-result-download"
    assert report.accepted_count == 1
    assert report.rejected_count == 0
    draw = report.accepted_draws[0]
    assert draw.game_code == "lotto649"
    assert draw.draw_no == "113000005"
    assert draw.draw_date == date(2024, 1, 12)
    assert draw.main_numbers == (3, 8, 14, 22, 31, 44)
    assert draw.special_numbers == (7,)


def test_official_draw_format_documents_standard_columns_and_ignored_metadata():
    required_canonical_names = {
        column.canonical_name
        for column in OFFICIAL_DRAW_FORMAT.columns
        if column.required
    }
    ignored_aliases = {
        alias
        for column in OFFICIAL_DRAW_FORMAT.columns
        if column.canonical_name.startswith("ignored_")
        for alias in column.aliases
    }

    assert OFFICIAL_DRAW_FORMAT.format_version == "taiwan-lottery-official-draws-v1"
    assert {
        "game_name",
        "draw_no",
        "draw_date",
        "main_number_1",
        "main_number_2",
        "main_number_3",
        "main_number_4",
        "main_number_5",
    }.issubset(required_canonical_names)
    assert {"銷售總額", "銷售注數", "總獎金"}.issubset(ignored_aliases)


def test_imported_official_draws_can_persist_idempotently():
    report = import_official_draw_csv_text(
        FIXTURE_PATH.read_text(encoding="utf-8"),
        source_id="taiwanlottery-result-download",
    )
    session_factory = _session_factory()

    with session_factory() as session:
        persist_draw_history(session, report.accepted_draws)
        persist_draw_history(session, report.accepted_draws)
        session.commit()

        draw_count = session.scalar(select(func.count()).select_from(LotteryDrawModel))
        lotto_draws = list_persisted_draws(session, "lotto649")

    assert draw_count == 3
    assert [draw.draw_no for draw in lotto_draws] == ["113000003"]
    assert lotto_draws[0].source == "taiwanlottery-result-download"


def test_import_cli_records_dry_run_job_when_database_url_is_provided(tmp_path, capsys):
    db_path = tmp_path / "imports.db"
    database_url = f"sqlite+pysqlite:///{db_path.as_posix()}"
    engine = create_engine(database_url)
    Base.metadata.create_all(engine)

    exit_code = import_official_draws_main(
        [
            "--path",
            str(FIXTURE_PATH),
            "--database-url",
            database_url,
        ]
    )

    assert exit_code == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["persisted"] is False
    assert payload["importJobRecorded"] is True
    assert payload["importJobId"]
    assert payload["formatVersion"] == "taiwan-lottery-official-draws-v1"
    assert payload["sourceChecksum"] == hashlib.sha256(FIXTURE_PATH.read_bytes()).hexdigest()
    assert payload["totalRows"] == 4
    assert payload["qualityReport"]["acceptedRows"] == 3


def _session_factory() -> sessionmaker[Session]:
    engine = create_engine(
        "sqlite+pysqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    return sessionmaker(bind=engine)
