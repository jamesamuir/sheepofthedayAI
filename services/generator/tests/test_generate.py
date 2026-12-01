from datetime import UTC, datetime

from sheep_generator.generate import generate_daily_sheep
from sheep_generator.providers import MockImageProvider


def test_generate_daily_sheep_builds_complete_result() -> None:
    now = datetime(2026, 10, 5, 0, 0, tzinfo=UTC)

    result = generate_daily_sheep(now, MockImageProvider())

    assert result.publication_date == "2026-10-04"
    assert result.image.provider_name == "mock"
    assert "AI-generated image" in result.prompt
    assert result.current_manifest["publicationDate"] == "2026-10-04"
    assert result.current_manifest["sheep"]["imageUrl"] == "/images/sheep/2026-10-04.png"
    assert result.current_manifest["sheep"]["provider"]["name"] == "mock"
    assert result.archive_item["date"] == "2026-10-04"
    assert result.archive_item["imageUrl"] == "/images/sheep/2026-10-04.png"


def test_generate_daily_sheep_is_deterministic_for_same_date() -> None:
    first = generate_daily_sheep(
        datetime(2026, 10, 5, 0, 0, tzinfo=UTC),
        MockImageProvider(),
    )
    second = generate_daily_sheep(
        datetime(2026, 10, 5, 3, 30, tzinfo=UTC),
        MockImageProvider(),
    )

    assert first.publication_date == second.publication_date
    assert first.traits == second.traits
    assert first.prompt == second.prompt
