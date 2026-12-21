from sheep_generator.traits import SheepTraits

MAX_PROMPT_LENGTH = 900


def build_image_prompt(traits: SheepTraits) -> str:
    prompt = (
        f"Create an AI-generated image of one charming sheep in a {traits.setting}. "
        f"The sheep is {traits.activity}, looks {traits.mood}, and wears a {traits.clothing}. "
        f"Include a {traits.accessory} nearby as a scene prop. "
        f"The weather or atmosphere is {traits.weather}. "
        f"Use this color palette: {traits.color_palette}. "
        f"Style: {traits.art_style}. "
        "The sheep is a natural four-legged sheep with hooves, no hands, no arms, "
        "no human-like limbs, and no human posture. "
        "Square composition, family-friendly, no text, no logos, no watermark, no humans."
    )

    if len(prompt) > MAX_PROMPT_LENGTH:
        raise ValueError("prompt is too long")

    return prompt
