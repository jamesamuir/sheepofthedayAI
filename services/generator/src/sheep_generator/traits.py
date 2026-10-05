from dataclasses import dataclass
from random import Random


@dataclass(frozen=True)
class SheepTraits:
    setting: str
    activity: str
    mood: str
    clothing: str
    accessory: str
    color_palette: str
    weather: str
    art_style: str


SETTINGS = [
    "abandoned observatory garden",
    "attic full of antique quilts",
    "bakery before sunrise",
    "brambly orchard path",
    "candlelit map room",
    "cloud-shaped island",
    "coastal lighthouse kitchen",
    "cozy greenhouse",
    "crooked village post office",
    "dewdrop-covered mushroom circle",
    "foggy hilltop",
    "forgotten railway platform",
    "friendly haunted conservatory",
    "glowing moss cave",
    "hilltop windmill",
    "honey-colored hayloft",
    "lantern festival meadow",
    "miniature train station",
    "moonlit meadow",
    "mossy stone bridge",
    "old bookbinder's workshop",
    "overgrown castle courtyard",
    "pocket-sized planetarium",
    "rainy cottage doorstep",
    "secret tea garden",
    "sleepy harbor at low tide",
    "snow-dusted village square",
    "sunlit laundry line",
    "tiny museum of buttons",
    "tiny village library",
    "warm barn loft",
    "wildflower apiary",
]

ACTIVITIES = [
    "arranging constellations on a chalkboard",
    "balancing a biscuit on its nose",
    "cataloging oddly shaped clouds",
    "checking a tiny pocket watch",
    "conducting a choir of teacups",
    "deciphering a recipe written on a leaf",
    "delivering a letter to nobody in particular",
    "dusting moonbeams off old shelves",
    "embroidering a weather report",
    "guarding a mysterious teapot",
    "hosting a midnight picnic",
    "inventing names for new kinds of fog",
    "knitting a scarf for a fence post",
    "measuring puddles with a brass ruler",
    "painting tiny portraits of clouds",
    "polishing a very important acorn",
    "practicing a speech for the moon",
    "reading fortunes from toast crumbs",
    "repairing a lantern with great seriousness",
    "sorting buttons by emotional intensity",
    "studying a hand-drawn map",
    "taking inventory of invisible hats",
    "teaching etiquette to a kettle",
    "translating birdsong into diagrams",
    "watering a suspiciously musical plant",
    "writing a field guide to naps",
]

MOODS = [
    "absurdly dignified",
    "bravely polite",
    "cautiously optimistic",
    "cheerfully cryptic",
    "deep in tiny thoughts",
    "deeply cozy",
    "dramatically serene",
    "gently mischievous",
    "heroically patient",
    "mildly bewildered",
    "oddly ceremonial",
    "peacefully astonished",
    "quietly triumphant",
    "secretly delighted",
    "sincerely mysterious",
    "softly determined",
    "suspiciously scholarly",
    "very pleased with itself",
    "warmly eccentric",
    "wonderfully overprepared",
]

CLOTHING = [
    "argyle sweater vest",
    "buttoned cardigan",
    "detective capelet",
    "embroidered shawl",
    "felt explorer hat",
    "flower crown",
    "green corduroy jacket",
    "knitted scarf",
    "little beret",
    "patchwork poncho",
    "polka-dot bow tie",
    "quilted coat",
    "rain boots",
    "soft bonnet",
    "striped pajamas",
    "tiny cloak",
    "tweed waistcoat",
    "velvet waistcoat",
    "woolly earmuffs",
    "yellow raincoat",
]

ACCESSORIES = [
    "brass lantern",
    "ceramic thimble",
    "checked picnic blanket",
    "compass that points toward snacks",
    "enamel mug",
    "enormous key",
    "folded star chart",
    "glass jar of firefly light",
    "handwritten field notebook",
    "little red wagon",
    "magnifying glass",
    "miniature easel",
    "mismatched teacup",
    "paper crown",
    "pocket telescope",
    "postage stamp collection",
    "ribbon-tied parcel",
    "silver dinner bell",
    "small wooden ladder",
    "stack of tiny books",
    "weather vane shaped like a turnip",
    "wind-up music box",
]

COLOR_PALETTES = [
    "apple red, oat cream, pine green, soft black",
    "butter yellow, fog gray, moss green, porcelain white",
    "candlelight gold, soot black, warm wool white, cranberry",
    "chamomile yellow, thyme green, cloud white, walnut brown",
    "clay red, fern green, parchment, charcoal",
    "cornflower blue, cream, russet, ink brown",
    "dusty rose, sage green, ivory, old brass",
    "fig purple, honey gold, lichen green, sheep white",
    "heather violet, peat brown, cream, storm blue",
    "juniper green, soft white, copper, rainy gray",
    "lavender gray, butter yellow, deep teal, wool white",
    "marigold, bottle green, linen white, espresso brown",
    "misty blue, soft white, plum, candlelight gold",
    "moss green, marzipan cream, raspberry, charcoal",
    "mulberry, pale mint, warm cream, toasted oat",
    "navy ink, sheep white, pumpkin, faded denim",
    "peacock teal, apricot, parchment, warm gray",
    "pear green, buttermilk, cinnamon, slate",
    "rosehip red, mushroom gray, milk white, forest green",
    "warm cream, moss green, ink brown, marigold",
]

WEATHER = [
    "clear starry sky",
    "crisp autumn breeze",
    "distant heat shimmer over the grass",
    "drifting dandelion seeds",
    "early frost sparkling on clover",
    "firefly twilight",
    "floating dust motes in golden light",
    "gentle rain",
    "glowing sunset haze",
    "lazy afternoon sun",
    "light snowfall",
    "low rolling mist",
    "meteor shower far overhead",
    "pale winter sunlight",
    "passing sunshower",
    "soft morning fog",
    "summer thunderclouds in the distance",
    "warm lamplight after rain",
    "wind full of loose flower petals",
    "winter moonlight",
]

ART_STYLES = [
    "colored pencil storybook spread",
    "cozy storybook illustration",
    "delicate watercolor with ink outlines",
    "embroidered textile illustration",
    "folk-art print with charming imperfections",
    "gentle risograph poster",
    "hand-painted ceramic tile style",
    "miniature diorama photograph style",
    "painted paper collage",
    "soft gouache painting with fine ink details",
    "slightly strange folk-art poster",
    "storybook oil pastel drawing",
    "tactile felt craft illustration",
    "vintage botanical plate parody",
    "warm editorial illustration with subtle weirdness",
    "whimsical editorial illustration",
    "woodblock-inspired children's book art",
]


def choose_traits(seed: str) -> SheepTraits:
    random = Random(seed)

    return SheepTraits(
        setting=random.choice(SETTINGS),
        activity=random.choice(ACTIVITIES),
        mood=random.choice(MOODS),
        clothing=random.choice(CLOTHING),
        accessory=random.choice(ACCESSORIES),
        color_palette=random.choice(COLOR_PALETTES),
        weather=random.choice(WEATHER),
        art_style=random.choice(ART_STYLES),
    )
