from dataclasses import asdict, dataclass
from datetime import UTC, date, datetime
from typing import Any

from sheep_generator.traits import SheepTraits


@dataclass(frozen=True)
class GeneratedSheep:
    publication_date: date
    title: str
    image_url: str
    alt: str
    traits: SheepTraits
    prompt: str
    provider_name: str
    model: str
    created_at: datetime


def utc_isoformat(value: datetime) -> str:
    if value.tzinfo is None:
        raise ValueError("datetime must be timezone-aware")

    return value.astimezone(UTC).isoformat().replace("+00:00", "Z")


def build_current_manifest(sheep: GeneratedSheep) -> dict[str, Any]:
    generated_at = utc_isoformat(sheep.created_at)

    return {
        "version": 1,
        "generatedAt": generated_at,
        "publicationDate": sheep.publication_date.isoformat(),
        "sheep": {
            "date": sheep.publication_date.isoformat(),
            "title": sheep.title,
            "imageUrl": sheep.image_url,
            "alt": sheep.alt,
            "traits": asdict(sheep.traits),
            "aiGenerated": True,
            "provider": {
                "name": sheep.provider_name,
                "model": sheep.model,
            },
            "createdAt": generated_at,
        },
    }


def build_archive_item(sheep: GeneratedSheep) -> dict[str, Any]:
    return {
        "date": sheep.publication_date.isoformat(),
        "title": sheep.title,
        "imageUrl": sheep.image_url,
        "alt": sheep.alt,
        "aiGenerated": True,
    }
