"""Read-only FTS5 search reused from the owner-authored Ringo codebase.

Source: services/ringo-core/ringo_core/brain/fts_memory.py
Snapshot: 76090800dd74a3f131f079374305b3141a2234b1
Author: Mateo Daniel Núñez
AI assistance: generalized the documentation and excluded operator words and
standalone numbers from query tokenization.
"""

import re
import sqlite3
from pathlib import Path
from typing import Any


def _expression(query: str) -> str:
    operators = {"and", "or", "not", "near"}
    words = [
        word
        for word in re.findall(r"\b\w+\b", query.lower())
        if len(word) > 1 and word not in operators and not word.isdigit()
    ]
    return " AND ".join(f'"{word}"' for word in words)


def search(
    index_path: str | Path,
    query: str,
    tier: str | None = None,
    project_id: str | None = None,
    limit: int = 10,
) -> list[dict[str, Any]]:
    path = Path(index_path)
    if not path.exists() or limit <= 0:
        return []
    expression = _expression(query)
    if not expression:
        return []
    sql = (
        "SELECT id,tier,project,tags,snippet(memories,4,'[',']','…',24) AS snippet,"
        "bm25(memories) AS score,path FROM memories WHERE memories MATCH ?"
    )
    params: list[Any] = [expression]
    if tier:
        sql += " AND tier = ?"
        params.append(tier)
    if project_id:
        sql += " AND project = ?"
        params.append(project_id)
    sql += " ORDER BY score LIMIT ?"
    params.append(limit)
    try:
        connection = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
        connection.row_factory = sqlite3.Row
        try:
            rows = connection.execute(sql, params).fetchall()
        finally:
            connection.close()
    except sqlite3.Error:
        return []
    return [dict(row) for row in rows]
