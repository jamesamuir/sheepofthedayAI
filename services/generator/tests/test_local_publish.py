import json
from datetime import UTC, date, datetime
from pathlib import Path

from sheep_generator.artifacts import ArtifactKeys, artifact_keys
from sheep_generator.generate import DailyGenerationResult, generate_daily_sheep
from sheep_generator.local_publish import write_publication_plan
from sheep_generator.providers import MockImageProvider
from sheep_generator.publication import PublicationPlan, build_publication_plan


def make_publication_plan() -> tuple[PublicationPlan, DailyGenerationResult, ArtifactKeys]:
    now = datetime(2026, 10, 5, 0, 0, tzinfo=UTC)
    result = generate_daily_sheep(now, MockImageProvider())
    keys = artifact_keys(date(2026, 10, 4))

    return build_publication_plan(result, keys), result, keys


def test_write_publication_plan_publishes_all_artifacts(tmp_path: Path) -> None:
    output_dir = tmp_path / "published"
    plan, _, _ = make_publication_plan()

    written_paths = write_publication_plan(plan, output_dir=output_dir)

    assert len(written_paths) == len(plan.artifacts)


def test_write_publication_plan_creates_nested_files(tmp_path: Path) -> None:
    output_dir = tmp_path / "published"
    plan, _, _ = make_publication_plan()

    written_paths = write_publication_plan(plan, output_dir=output_dir)

    for artifact, written_path in zip(plan.artifacts, written_paths, strict=True):
        destination = output_dir / artifact.key
        assert destination == written_path
        assert destination.exists()


def test_write_publication_plan_writes_exact_image_bytes(tmp_path: Path) -> None:
    output_dir = tmp_path / "published"
    plan, result, keys = make_publication_plan()

    write_publication_plan(plan, output_dir=output_dir)

    assert (output_dir / keys.image).read_bytes() == result.image.content


def test_write_publication_plan_writes_valid_json_manifests(tmp_path: Path) -> None:
    output_dir = tmp_path / "published"
    plan, _, keys = make_publication_plan()

    write_publication_plan(plan, output_dir=output_dir)

    current_manifest = json.loads((output_dir / keys.current_manifest).read_text())
    archive_manifest = json.loads((output_dir / keys.archive_manifest).read_text())

    assert current_manifest["publicationDate"] == "2026-10-04"
    assert archive_manifest["items"][0]["date"] == "2026-10-04"
