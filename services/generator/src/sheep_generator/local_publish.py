from pathlib import Path

from sheep_generator.publication import PublicationPlan


def write_publication_plan(plan: PublicationPlan, output_dir: Path) -> list[Path]:
    written_paths: list[Path] = []

    for artifact in plan.artifacts:
        destination = output_dir / artifact.key
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(artifact.body)
        written_paths.append(destination)

    return written_paths
