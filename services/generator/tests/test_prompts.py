from sheep_generator.prompts import build_image_prompt
from sheep_generator.traits import SheepTraits, choose_traits


def test_choose_traits_is_deterministic_for_seed() -> None:
    assert choose_traits("2026-10-05") == choose_traits("2026-10-05")


def test_choose_traits_changes_for_different_seed() -> None:
    assert choose_traits("2026-10-05") != choose_traits("2026-10-06")


def test_build_image_prompt_contains_traits() -> None:
    traits = SheepTraits(
        setting="moonlit meadow",
        activity="studying a hand-drawn map",
        mood="suspiciously scholarly",
        clothing="tiny cloak",
        accessory="brass lantern",
        color_palette="warm cream, moss green, ink brown, marigold",
        weather="clear starry sky",
        art_style="cozy storybook illustration",
    )

    prompt = build_image_prompt(traits)

    assert "moonlit meadow" in prompt
    assert "brass lantern" in prompt
    assert "no hands, no arms" in prompt
    assert "no text" in prompt
    assert len(prompt) <= 900
