"""Isolated SQL fixtures for curriculum checks.

This module is deliberately data-only. The Academy never accepts learner SQL or
runs it on the host. Tests load these fixtures into a private in-memory SQLite
database and execute only the fixed canonical queries declared here. That keeps
the joins, aggregates, and subqueries used in the lessons honest without
creating a code or SQL runner endpoint.
"""

from __future__ import annotations

# Small, deterministic dataset used by the SQL mastery lessons and drills.
# Four customers, three of them with orders, so LEFT JOIN, GROUP BY, HAVING,
# subqueries, and the NULL trap can all be demonstrated without ambiguity.
FIXTURE_SCHEMA = """
CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);
CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers(id),
    total INTEGER NOT NULL
);
INSERT INTO customers(id, name) VALUES
    (1, 'Ana'),
    (2, 'Beto'),
    (3, 'Carla'),
    (4, 'Diego');
INSERT INTO orders(id, customer_id, total) VALUES
    (1, 1, 120),
    (2, 1, 90),
    (3, 1, 200),
    (4, 1, 150),
    (5, 2, 80),
    (6, 2, 70),
    (7, 3, 40);
"""

# Each entry mirrors a query taught in the SQL lessons. The expected rows are
# checked by tests, so a content edit that breaks a join or an aggregate fails
# the suite instead of misleading a learner.
CANONICAL_QUERIES: list[dict[str, object]] = [
    {
        "id": "left-join-customers-without-orders",
        "lesson_slug": "sql-joins-groupby-having-subqueries",
        "sql": (
            "SELECT c.id, c.name\n"
            "FROM customers AS c\n"
            "LEFT JOIN orders AS o ON o.customer_id = c.id\n"
            "WHERE o.id IS NULL\n"
            "ORDER BY c.id"
        ),
        "expected": [(4, "Diego")],
    },
    {
        "id": "orders-per-customer",
        "lesson_slug": "sql-joins-groupby-having-subqueries",
        "sql": (
            "SELECT customer_id, COUNT(*) AS order_count\n"
            "FROM orders\n"
            "GROUP BY customer_id\n"
            "ORDER BY customer_id"
        ),
        "expected": [(1, 4), (2, 2), (3, 1)],
    },
    {
        "id": "group-by-having-more-than-three",
        "lesson_slug": "sql-joins-groupby-having-subqueries",
        "sql": (
            "SELECT customer_id, COUNT(*) AS order_count\n"
            "FROM orders\n"
            "GROUP BY customer_id\n"
            "HAVING COUNT(*) > 3\n"
            "ORDER BY order_count DESC"
        ),
        "expected": [(1, 4)],
    },
    {
        "id": "left-join-coalesce-total-over-500",
        "lesson_slug": "sql-joins-groupby-having-subqueries",
        "sql": (
            "SELECT c.id, c.name, COALESCE(SUM(o.total), 0) AS total\n"
            "FROM customers AS c\n"
            "LEFT JOIN orders AS o ON o.customer_id = c.id\n"
            "GROUP BY c.id, c.name\n"
            "HAVING COALESCE(SUM(o.total), 0) > 500\n"
            "ORDER BY total DESC"
        ),
        "expected": [(1, "Ana", 560)],
    },
    {
        "id": "subquery-customers-with-large-order",
        "lesson_slug": "sql-debugging-mock-exam",
        "sql": (
            "SELECT DISTINCT c.id, c.name\n"
            "FROM customers AS c\n"
            "WHERE c.id IN (\n"
            "    SELECT o.customer_id FROM orders AS o WHERE o.total > 100\n"
            ")\n"
            "ORDER BY c.id"
        ),
        "expected": [(1, "Ana")],
    },
    {
        "id": "null-trap-where-turns-left-join-inner",
        "lesson_slug": "sql-debugging-mock-exam",
        # A WHERE condition on the right table removes unmatched customers.
        # The fixture proves the classic mistake: only three customers remain.
        "sql": (
            "SELECT COUNT(DISTINCT c.id) AS customers\n"
            "FROM customers AS c\n"
            "LEFT JOIN orders AS o ON o.customer_id = c.id\n"
            "WHERE o.total > 0"
        ),
        "expected": [(3,)],
    },
    {
        "id": "not-exists-preserves-customers-without-orders",
        "lesson_slug": "sql-debugging-mock-exam",
        "sql": (
            "SELECT c.id, c.name\n"
            "FROM customers AS c\n"
            "WHERE NOT EXISTS (\n"
            "    SELECT 1 FROM orders AS o WHERE o.customer_id = c.id\n"
            ")\n"
            "ORDER BY c.id"
        ),
        "expected": [(4, "Diego")],
    },
]

__all__ = ["CANONICAL_QUERIES", "FIXTURE_SCHEMA"]
