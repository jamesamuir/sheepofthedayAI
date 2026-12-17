import argparse
import json
from datetime import UTC, datetime
from pathlib import Path

import pytest

from sheep_generator.cli import build_parser, parse_datetime, run_local_generation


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

    assert (output_dir / "images/sheep/2026-10-04.png").exists()
    assert (output_dir / "manifests/current.json").exists()
    assert (output_dir / "manifests/archive.json").exists()

    current = json.loads((output_dir / "manifests/current.json").read_text())
    assert current["publicationDate"] == "2026-10-04"

def test_parser_defaults_provider_to_mock(tmp_path: Path) -> None:
    parser = build_parser()
    args = parser.parse_args([
        "--output-dir",
        str(tmp_path)
    ])
    assert args.provider == "mock"

def test_parser_accepts_mock_provider(tmp_path: Path) -> None:
    parser = build_parser()

    args = parser.parse_args([
        "--output-dir",
        str(tmp_path),
        "--provider",
        "mock",
    ])

    assert args.provider == "mock"

def test_parser_accepts_bedrock_provider(tmp_path: Path) -> None:
    parser = build_parser()

    args = parser.parse_args([
        "--output-dir",
        str(tmp_path),
        "--provider",
        "bedrock-stable-image",
    ])

    assert args.provider == "bedrock-stable-image"

def test_parser_rejects_unknown_provider(tmp_path: Path ) -> None:
    parser = build_parser()

    with pytest.raises(SystemExit):
        parser.parse_args([
            "--output-dir",
            str(tmp_path),
            "--provider",
            "hotdog"
        ])