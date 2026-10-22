import argparse
import json
from datetime import UTC, datetime
from pathlib import Path

import pytest

from sheep_generator.cli import parse_datetime, run_local_generation


def test_parse_datetime_accepts_z_timezone() -> None:
    parsed = parse_datetime("2026-10-05T00:00:00Z")

    assert parsed.isoformat() == "2026-10-05T00:00:00+00:00"


def test_parse_datetime_rejects_naive_datetime() -> None:
    with pytest.raises(argparse.ArgumentTypeError, match="timezone"):
        parse_datetime("2026-10-05T00:00:00")


def test_run_local_generation_writes_expected_files(tmp_path: Path) -> None:
    output_dir = tmp_path / "published"
    now = datetime(2026, 10, 5, 0, 0, tzinfo=UTC)

    run_local_generation(output_dir, now)

    assert (output_dir / "images/2026/10/04/sheep.png").exists()
    assert (output_dir / "manifests/current.json").exists()
    assert (output_dir / "manifests/archive.json").exists()

    current = json.loads((output_dir / "manifests/current.json").read_text())
    assert current["publicationDate"] == "2026-10-04"
