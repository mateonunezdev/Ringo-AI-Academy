"""The SQL curriculum is backed by isolated, read-only fixtures.

Only the fixed queries in ``sql_fixtures`` are executed, against a private
in-memory database. No learner SQL and no learner code reaches the host.
"""

from __future__ import annotations

import sqlite3

from academy_api.curriculum import LESSON_BY_SLUG
from academy_api.curriculum.drills import DRILLS
from academy_api.curriculum.sql_fixtures import CANONICAL_QUERIES, FIXTURE_SCHEMA


def test_sql_fixtures_produce_the_documented_results() -> None:
    connection = sqlite3.connect(":memory:")
    try:
        connection.executescript(FIXTURE_SCHEMA)
        for item in CANONICAL_QUERIES:
            rows = [tuple(row) for row in connection.execute(str(item["sql"])).fetchall()]
            assert rows == [tuple(row) for row in item["expected"]], item["id"]
    finally:
        connection.close()


def test_each_canonical_query_points_at_a_real_sql_lesson() -> None:
    slugs = {str(item["lesson_slug"]) for item in CANONICAL_QUERIES}
    assert "sql-joins-groupby-having-subqueries" in slugs
    assert "sql-debugging-mock-exam" in slugs
    for slug in slugs:
        lesson = LESSON_BY_SLUG[slug]
        text = (
            lesson["content"]["explanation"]["en"]
            + " "
            + lesson["content"]["explanation"]["es"]
        ).lower()
        assert "sql" in text or "consulta" in text


def test_sql_drills_are_safe_predefined_checks() -> None:
    sql_drills = [drill for drill in DRILLS if drill["topic"] == "sql"]
    assert len(sql_drills) >= 6
    for drill in sql_drills:
        assert drill["lesson_slug"] in LESSON_BY_SLUG
        assert len(drill["options"]) >= 3
        # Scoring is a fixed option comparison, never an execution path.
        assert 0 <= drill["correct_index"] < len(drill["options"])
        assert drill["prompt"]["en"] and drill["prompt"]["es"]
