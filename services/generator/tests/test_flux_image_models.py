import pytest

from sheep_generator.cloudflare.flux_klein_models import (
    FLUX_KLEIN_MAX_SEED,
    build_flux_klein_request,
)


def test_build_flux_klein_request_has_flux_image_shape() -> None:
    request = build_flux_klein_request("a cozy sheep in a meadow", seed=123)

    assert request == {
        "prompt": "a cozy sheep in a meadow",
        "width": "1024",
        "height": "1024",
        "seed": "123",        
    }


def test_build_flux_klein_request_rejects_empty_prompt() -> None:
    with pytest.raises(ValueError, match="prompt must not be empty"):
        build_flux_klein_request("   ", seed=123)


def test_build_flux_klein_request_rejects_seed_outside_range() -> None:
    with pytest.raises(ValueError, match="seed must be between"):
        build_flux_klein_request("a cozy sheep", seed=-1)

    with pytest.raises(ValueError, match="seed must be between"):
        build_flux_klein_request("a cozy sheep", seed=FLUX_KLEIN_MAX_SEED + 1)
