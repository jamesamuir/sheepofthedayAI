from dataclasses import dataclass
from datetime import datetime

from sheep_generator.dates import publication_date
from sheep_generator.manifests import GeneratedSheep, build_archive_item, build_current_manifest
from sheep_generator.prompts import build_image_prompt
from sheep_generator.providers import GeneratedImage, ImageProvider
from sheep_generator.traits import SheepTraits, choose_traits


@dataclass(frozen=True)
class DailyGenerationResult:
    publication_date: str
    traits: SheepTraits
    prompt: str
    image: GeneratedImage
    current_manifest: dict
    archive_item: dict


def generate_daily_sheep(now: datetime, provider: ImageProvider) -> DailyGenerationResult:
    pub_date = publication_date(now)
    traits = choose_traits(pub_date.isoformat())
    prompt = build_image_prompt(traits=traits)
    image = provider.generate(prompt)

    sheep = GeneratedSheep(
        publication_date=pub_date,
        title=f"Sheep of {pub_date.isoformat()}",
        image_url=f"/images/sheep/{pub_date.isoformat()}.png",
        alt=f"AI-generated image of a sheep in a {traits.setting}.",
        traits=traits,
        prompt=prompt,
        provider_name=image.provider_name,
        model=image.model,
        created_at=now,
    )

    return DailyGenerationResult(
        publication_date=pub_date.isoformat(),
        traits=traits,
        prompt=prompt,
        image=image,
        current_manifest=build_current_manifest(sheep),
        archive_item=build_archive_item(sheep),
    )
