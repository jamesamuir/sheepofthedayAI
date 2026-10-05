from datetime import UTC, datetime

import pytest

from sheep_generator.dates import publication_date


def test_publication_date_uses_eastern_time() -> None:
    now = datetime(2026, 10, 5, 0, 0, tzinfo=UTC)

    assert publication_date(now).isoformat() == "2026-10-04"


def test_publication_date_rejects_naive_datetime() -> None:
    now = datetime(2026, 10, 5, 0, 0)  # noqa: DTZ001

    with pytest.raises(ValueError, match="timezone-aware"):
        publication_date(now)
