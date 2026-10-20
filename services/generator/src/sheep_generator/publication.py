from dataclasses import dataclass
from typing import Any

from sheep_generator.artifacts import ArtifactKeys
from sheep_generator.generate import DailyGenerationResult


@dataclass(frozen=True)
class PlannedArtifact:
    key: str
    content_type: str
    body: bytes


@dataclass(frozen=True)
class PublicationPlan:
    artifacts: list[PlannedArtifact]


def json_bytes(value: dict[str, Any]) -> bytes:
    import json

    return json.dumps(value, indent=2, sort_keys=True).encode("utf-8")


def build_publication_plan(result: DailyGenerationResult, keys: ArtifactKeys) -> PublicationPlan:
    return PublicationPlan(
        artifacts=[
            PlannedArtifact(
                key=keys.started_marker,
                content_type="application/json",
                body=json_bytes({"publicationDate": result.publication_date, "status": "started"}),
            ),
            PlannedArtifact(
                key=keys.image,
                content_type=result.image.content_type,
                body=result.image.content,
            ),
            PlannedArtifact(
                key=keys.sheep_metadata,
                content_type="application/json",
                body=json_bytes(result.current_manifest["sheep"]),
            ),
            PlannedArtifact(
                key=keys.archive_manifest,
                content_type="application/json",
                body=json_bytes({"version": 1, "items": [result.archive_item]}),
            ),
            PlannedArtifact(
                key=keys.current_manifest,
                content_type="application/json",
                body=json_bytes(result.current_manifest),
            ),
            PlannedArtifact(
                key=keys.completed_marker,
                content_type="application/json",
                body=json_bytes({"publicationDate": result.publication_date, "status": "completed"}),
            ),
        ]
    )
