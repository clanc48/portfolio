"""Blackridge fictional project gallery, with safe fallback when media is absent."""
from django.contrib.staticfiles import finders
from django.templatetags.static import static

WIDTHS = (480, 768, 1200, 1584)
# Each tuple is (asset identifier or legacy SVG filename, descriptive caption).
GALLERIES = {
    "Ridge House": [
        ("blackridge-ridge-house-hero.svg", "Mountain residence overlooking an alpine lake"),
        ("blackridge-ridge-house-winter.svg", "Ridge House exterior in winter"),
        ("blackridge-ridge-house-interior.svg", "Living room with panoramic glazing"),
        ("br-rh-004", "Custom oak kitchen with a stone island and lake views"),
        ("br-rh-005", "Primary bedroom overlooking the mountain lake"),
        ("br-rh-006", "Outdoor terrace with a stone fireplace and lake views"),
    ],
    "Pine Hollow": [
        ("blackridge-pine-hollow-twilight.svg", "Low-profile woodland residence at twilight"),
        ("br-ph-002", "Daytime arrival at the woodland residence"),
        ("br-ph-003", "Private landscaped courtyard"),
        ("br-ph-004", "Living room with a stone fireplace and forest views"),
        ("br-ph-005", "Dark walnut kitchen facing the forest courtyard"),
        ("br-ph-006", "Primary bedroom overlooking mature pines"),
    ],
    "Mill Creek Addition": [
        ("blackridge-mill-creek-addition.svg", "Historic stone residence with contemporary addition"),
        ("br-mc-002", "Preserved historic stone elevation"),
        ("br-mc-003", "Contemporary steel and glass addition beside the stone house"),
    ],
}


def _photo(key, caption):
    if key.endswith(".svg"):
        path = f"media/{key}"
        if finders.find(path):
            return {"src": static(path), "caption": caption, "width": 1600, "height": 1000}
        return None
    variants = {}
    for ext in ("webp", "avif"):
        variants[ext] = [(w, static(path)) for w in WIDTHS
                         if finders.find(path := f"media/projects/{key}-{w}.{ext}")]
    if not variants["webp"]:
        return None
    width, src = variants["webp"][-1]
    return {
        "src": src, "caption": caption, "width": width, "height": width * 5 // 8,
        "webp": ", ".join(f"{url} {w}w" for w, url in variants["webp"]),
        "avif": ", ".join(f"{url} {w}w" for w, url in variants["avif"]),
    }


def with_galleries(projects):
    return [
        {**project, "gallery": [photo for key, caption in GALLERIES.get(project["name"], [])
                                 if (photo := _photo(key, caption)) is not None]}
        for project in projects
    ]
