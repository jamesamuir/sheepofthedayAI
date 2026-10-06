from datetime import UTC, date, datetime

import pytest

from sheep_generator.manifests import (
    GeneratedSheep,
    build_archive_item,
    build_current_manifest,
    utc_isoformat,
)
from sheep_generator.traits import SheepTraits


def make_generated_sheep() -> GeneratedSheep:
    now = datetime(2026, 10, 5, 0, 0, tzinfo=UTC)

    return GeneratedSheep(
        publication_date=date(2026, 10, 4),
        title="Mabel Consults the Moon Map",
        image_url="/sample-sheep.svg",
        alt="AI-generated storybook illustration of a sheep wearing a tiny cloak and studying a moon map.",
        traits=SheepTraits(
            setting="moonlit meadow",
            activity="studying a hand-drawn map",
            mood="suspiciously scholarly",
            clothing="tiny cloak",
            accessory="brass lantern",
            color_palette="warm cream, moss green, ink brown, marigold",
            weather="clear starry sky",
            art_style="cozy storybook illustration",
        ),
        prompt="test",
        provider_name="test",
        model="test",
        created_at=now,
    )


def test_utc_isoformat_converts_to_trailing_z() -> None:
    now = datetime(2026, 10, 5, 0, 0, tzinfo=UTC)

    assert utc_isoformat(now) == "2026-10-05T00:00:00Z"


def test_utc_isoformat_rejects_naive_datetime() -> None:
    now = datetime(2026, 10, 5, 0, 0)  # noqa: DTZ001

    with pytest.raises(ValueError, match="timezone-aware"):
        utc_isoformat(now)


def test_build_current_manifest_has_contract_shape() -> None:
    current = build_current_manifest(make_generated_sheep())

    assert current["version"] == 1
    assert current["generatedAt"] == "2026-10-05T00:00:00Z"
    assert current["publicationDate"] == "2026-10-04"
    assert current["sheep"]["date"] == "2026-10-04"
    assert current["sheep"]["createdAt"] == "2026-10-05T00:00:00Z"
    assert current["sheep"]["traits"] == {
        "setting": "moonlit meadow",
        "activity": "studying a hand-drawn map",
        "mood": "suspiciously scholarly",
        "clothing": "tiny cloak",
        "accessory": "brass lantern",
        "color_palette": "warm cream, moss green, ink brown, marigold",
        "weather": "clear starry sky",
        "art_style": "cozy storybook illustration",
    }

    assert current["sheep"]["provider"] == {
        "name": "test",
        "model": "test",
    }


def test_build_archive_item_is_intentionally_smaller() -> None:
    archive_item = build_archive_item(make_generated_sheep())

    assert archive_item == {
        "date": "2026-10-04",
        "title": "Mabel Consults the Moon Map",
        "imageUrl": "/sample-sheep.svg",
        "alt": "AI-generated storybook illustration of a sheep wearing a tiny cloak and studying a moon map.",
        "aiGenerated": True,
    }

    assert "prompt" not in archive_item
    assert "provider" not in archive_item
    assert "traits" not in archive_item
    assert "createdAt" not in archive_item
