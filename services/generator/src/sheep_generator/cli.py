import argparse
from datetime import datetime
from pathlib import Path

import boto3

from sheep_generator.artifacts import artifact_keys
from sheep_generator.generate import generate_daily_sheep
from sheep_generator.local_publish import write_publication_plan
from sheep_generator.provider_factory import create_image_provider
from sheep_generator.publication import build_publication_plan


def create_bedrock_client(provider_name: str) -> object:
    client = None

    if (provider_name == "bedrock-stable-image"):
        client = boto3.client("bedrock-runtime", region_name="us-west-2")
        return client

    return None


def parse_datetime(value: str) -> datetime:
    parsed = datetime.fromisoformat(value)

    if parsed.tzinfo is None:
        raise argparse.ArgumentTypeError("--now must include a timezone")
    return parsed


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--now", type=parse_datetime)
    parser.add_argument("--provider", choices=["mock", "bedrock-stable-image"], default="mock")
    return parser


def run_local_generation(output_dir: Path, now: datetime | None = None, provider:str = "mock") -> list[Path]:
    client = create_bedrock_client(provider_name=provider)
    image_provider = create_image_provider(provider, client=client)
    result = generate_daily_sheep(now or datetime.now().astimezone(), image_provider)
    publication_date = datetime.fromisoformat(result.publication_date).date()
    keys = artifact_keys(publication_date)
    plan = build_publication_plan(result, keys)

    return write_publication_plan(plan, output_dir)


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    written_paths = run_local_generation(args.output_dir, args.now, args.provider)

    for path in written_paths:
        print(path)


if __name__ == "__main__":
    main()
