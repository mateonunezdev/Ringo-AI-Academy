"""Mock exam templates assembled from the timed drill bank."""

from __future__ import annotations

from typing import Any

from .tracks import L

EXAMS: list[dict[str, Any]] = [
    {
        "id": "family-readiness-1",
        "title": L("Family readiness mock exam", "Examen simulado de preparación familiar"),
        "description": L(
            "A balanced logic, algorithms, and SQL check for the 7-14 day preparation window.",
            "Una prueba equilibrada de lógica, algoritmos y SQL para la ventana de preparación de 7-14 días.",
        ),
        "duration_minutes": 20,
        "pass_score": 0.7,
        "question_ids": [
            "logic-loop-trace",
            "logic-edge-case",
            "logic-debug-hypothesis",
            "alg-binary-search",
            "alg-nested-loops",
            "alg-recursion-base",
            "alg-merge-sort",
            "sql-where-having",
            "sql-join-types",
            "sql-groupby",
            "sql-null",
            "sql-parameterization",
        ],
        "sections": [
            {"topic": "logic", "label": L("Logic and debugging", "Lógica y depuración")},
            {"topic": "algorithm", "label": L("Algorithms", "Algoritmos")},
            {"topic": "sql", "label": L("SQL", "SQL")},
        ],
    },
    {
        "id": "sql-mastery-1",
        "title": L("SQL mastery mock exam", "Examen simulado de dominio de SQL"),
        "description": L(
            "Joins, grouping, HAVING, subqueries, NULL, indexes, transactions, and injection safety.",
            "Joins, agrupación, HAVING, subconsultas, NULL, índices, transacciones y seguridad ante inyección.",
        ),
        "duration_minutes": 15,
        "pass_score": 0.7,
        "question_ids": [
            "sql-where-having",
            "sql-join-types",
            "sql-groupby",
            "sql-subquery",
            "sql-null",
            "sql-index",
            "sql-transaction",
            "sql-parameterization",
        ],
        "sections": [
            {"topic": "sql", "label": L("SQL", "SQL")},
        ],
    },
    {
        "id": "algorithm-mastery-1",
        "title": L("Algorithm mastery mock exam", "Examen simulado de dominio de algoritmos"),
        "description": L(
            "Complexity, search, sort, recursion, and the preconditions that make algorithms correct.",
            "Complejidad, búsqueda, ordenamiento, recursión y las precondiciones que hacen correctos los algoritmos.",
        ),
        "duration_minutes": 15,
        "pass_score": 0.7,
        "question_ids": [
            "alg-binary-search",
            "alg-nested-loops",
            "alg-recursion-base",
            "alg-merge-sort",
            "alg-linear-search",
            "alg-sorted-precondition",
            "alg-recursion-progress",
        ],
        "sections": [
            {"topic": "algorithm", "label": L("Algorithms", "Algoritmos")},
        ],
    },
]

EXAM_BY_ID: dict[str, dict[str, Any]] = {exam["id"]: exam for exam in EXAMS}
