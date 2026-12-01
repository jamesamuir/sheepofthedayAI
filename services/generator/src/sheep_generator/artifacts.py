from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class ArtifactKeys:
    image: str
    sheep_metadata: str
    current_manifest: str
    archive_manifest: str
    started_marker: str
    completed_marker: str


def artifact_keys(publication_date: date, image_extension: str = "png") -> ArtifactKeys:
    image_extension = image_extension.removeprefix(".")

    date_text = publication_date.isoformat()
    year = f"{publication_date:%Y}"
    month = f"{publication_date:%m}"
    day = f"{publication_date:%d}"

    return ArtifactKeys(
        image=f"images/sheep/{year}-{month}-{day}.{image_extension}",
        sheep_metadata=f"sheep/{date_text}.json",
        current_manifest="manifests/current.json",
        archive_manifest="manifests/archive.json",
        started_marker=f"locks/{date_text}.started.json",
        completed_marker=f"locks/{date_text}.completed.json",
    )

