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
        ("br-mc-004", "Open-plan living room within the contemporary addition"),
        ("br-mc-005-alt", "Exterior view of the glazed connection between old and new"),
        ("br-mc-005", "Interior transition between historic masonry and contemporary construction"),
        ("br-mc-006", "Close-up of historic masonry meeting modern steel and glass"),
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


# Alternate compositions are explicitly separate from the outstanding original briefs.
SECTION_MEDIA = {
    "services.html": [
        ("br-co-001", "Custom residence under construction"),
        ("br-co-003", "Precision oak timber joinery"),
    ],
    "process.html": [
        ("br-co-002", "Architectural planning with drawings and a scale model"),
        ("br-co-004-alt", "Material samples and drawings in the design studio"),
        ("br-co-004", "Natural stone, oak and metal material selection"),
        ("br-co-005", "Construction site supervision"),
    ],
    "contact.html": [
        ("br-co-006-alt", "Collaborative project planning around a studio table"),
        ("br-co-006", "Architect and prospective homeowners discussing plans"),
    ],
}


def section_media(template_name):
    photos = [photo for key, caption in SECTION_MEDIA.get(template_name, [])
              if (photo := _photo(key, caption)) is not None]
    return {"hero_photo": photos[0] if photos else None, "section_photos": photos[1:]}
