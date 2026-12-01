from datetime import date

from sheep_generator.artifacts import artifact_keys


def test_artifact_keys_are_deterministic_for_publication_dates() -> None:
    first = artifact_keys(date(2026, 10, 4))
    second = artifact_keys(date(2026, 10, 4))

    assert first == second


def test_artifact_keys_include_generated_sheep_image_path() -> None:
    keys = artifact_keys(date(2026, 10, 4))

    assert keys.image == "images/sheep/2026-10-04.png"
    assert keys.sheep_metadata == "sheep/2026-10-04.json"
    assert keys.current_manifest == "manifests/current.json"
    assert keys.archive_manifest == "manifests/archive.json"
    assert keys.started_marker == "locks/2026-10-04.started.json"
    assert keys.completed_marker == "locks/2026-10-04.completed.json"


def test_artifact_keys_normalize_extension() -> None:
    keys = artifact_keys(date(2026, 10, 4), ".webp")

    assert keys.image == "images/sheep/2026-10-04.webp"
