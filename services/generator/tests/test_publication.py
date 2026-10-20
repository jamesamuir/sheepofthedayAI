import json
from datetime import UTC, date, datetime
from typing import Any

from sheep_generator.artifacts import ArtifactKeys, artifact_keys
from sheep_generator.generate import DailyGenerationResult, generate_daily_sheep
from sheep_generator.providers import MockImageProvider
from sheep_generator.publication import PublicationPlan, build_publication_plan


def make_publication_plan() -> tuple[PublicationPlan, DailyGenerationResult, ArtifactKeys]:
    now = datetime(2026, 10, 5, 0, 0, tzinfo=UTC)
    result = generate_daily_sheep(now, MockImageProvider())
    keys = artifact_keys(date(2026, 10, 4))

    return build_publication_plan(result, keys), result, keys


def test_keys_are_in_safe_order() -> None:
    plan, _, keys = make_publication_plan()

    assert [artifact.key for artifact in plan.artifacts] == [
        keys.started_marker,
        keys.image,
        keys.sheep_metadata,
        keys.archive_manifest,
        keys.current_manifest,
        keys.completed_marker,
    ]


def test_image_body_content_type_from_provider_result() -> None:
    plan, result, keys = make_publication_plan()
    image_artifact = next(artifact for artifact in plan.artifacts if artifact.key == keys.image)

    assert image_artifact.content_type == result.image.content_type
    assert image_artifact.body == result.image.content


def test_json_bodies_are_bytes() -> None:
    plan, _, _ = make_publication_plan()

    for artifact in plan.artifacts:
        if artifact.content_type == "application/json":
            assert isinstance(artifact.body, bytes)
            parsed_body: Any = json.loads(artifact.body.decode("utf-8"))
            assert parsed_body


def test_current_manifest_appears_after_image_and_metadata() -> None:
    plan, _, keys = make_publication_plan()
    planned_keys = [artifact.key for artifact in plan.artifacts]

    current_manifest_index = planned_keys.index(keys.current_manifest)
    image_index = planned_keys.index(keys.image)
    sheep_metadata_index = planned_keys.index(keys.sheep_metadata)

    assert current_manifest_index > image_index
    assert current_manifest_index > sheep_metadata_index
