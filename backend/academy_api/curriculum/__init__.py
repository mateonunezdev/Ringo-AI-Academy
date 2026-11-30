"""Education 2.0 curriculum data.

The module is data-only. Database seeding, API shaping, and localization are
handled by ``academy_api.database`` and the frontend. Every lesson has a stable
slug so content can be updated without changing the integer id used by the
existing ``progress`` table.
"""

from __future__ import annotations

from typing import Any

from academy_api.content import ACTIVITIES as _LEGACY_ACTIVITIES

from .day1 import LESSONS as _DAY_1
from .days2_4 import LESSONS as _DAYS_2_4
from .days5_7 import LESSONS as _DAYS_5_7
from .days8_10 import LESSONS as _DAYS_8_10
from .tracks import PATHS, TRACKS

LESSONS: list[dict[str, Any]] = _DAY_1 + _DAYS_2_4 + _DAYS_5_7 + _DAYS_8_10
LESSON_BY_SLUG = {lesson["slug"]: lesson for lesson in LESSONS}
TRACK_BY_SLUG = {track["slug"]: track for track in TRACKS}

# The original seed lessons remain available in fresh databases. In an existing
# database the migration assigns these same slugs in place, preserving ids and
# progress rows.
LEGACY_ACTIVITIES: list[dict[str, Any]] = [
    {
        **activity,
        "slug": f"legacy-{activity['track_slug']}-{activity['position']}",
        "day": None,
        "estimated_minutes": 10,
    }
    for activity in _LEGACY_ACTIVITIES
]

__all__ = [
    "LEGACY_ACTIVITIES",
    "LESSONS",
    "LESSON_BY_SLUG",
    "PATHS",
    "TRACKS",
    "TRACK_BY_SLUG",
]
