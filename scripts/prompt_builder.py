"""Prompt builder: turns a sticker into a paste-ready image prompt.

Design goal is NOT pretty prose. The goal is: white background, cut edge,
no shadow -> the generated image can be cut out and used as a real sticker.
"""

from __future__ import annotations

STYLE_WORDS = {
    "old_street": "retro illustration style, slightly faded colors, hand-drawn texture",
    "rain_night_study": "soft watercolor illustration, muted cool tones, cozy lighting",
    "autumn_forest": "warm storybook illustration, soft edges, autumn palette",
    "cyber_alley": "cyberpunk illustration, neon rim light, high contrast",
    "retro_store": "retro pop illustration, flat shapes, print halftone texture",
    "apocalypse_ruins": "post-apocalyptic concept art, desaturated, gritty texture",
    "star_window": "dreamy illustration, deep blue palette, soft glow",
    "undersea_lab": "underwater sci-fi illustration, teal palette, volumetric light",
    "interstellar_pod": "clean sci-fi illustration, cold white light, metallic surfaces",
    "old_bookstore": "warm vintage illustration, paper grain, soft amber light",
    "garden_courtyard": "chinese ink illustration, muted mineral pigments, fine linework",
    "tea_room": "chinese ink illustration, warm paper tones, delicate brushwork",
    "chapel": "european storybook illustration, warm chiaroscuro, etched texture",
    "euro_kitchen": "retro pop illustration, flat shapes, warm halftone texture",
    "mushroom_house": "whimsical storybook illustration, rounded shapes, soft gradient",
    "winter_town": "cozy winter illustration, soft snow haze, muted blue palette",
    "lighthouse": "moody coastal illustration, deep blue palette, dramatic beam light",
    "rooftop_night": "cyberpunk illustration, neon rim light, high contrast",
    "last_subway": "clean sci-fi illustration, cold fluorescent light, metallic surfaces",
    "midnight_diner": "warm japanese illustration, lantern glow, cozy texture",
    "flower_shop": "soft botanical illustration, warm daylight, delicate petals",
    "cafe_window": "cozy cafe illustration, warm amber light, paper grain",
    "classroom": "clean flat illustration, soft daylight, muted school palette",
    "music_room": "retro pop illustration, warm stage light, flat shapes",
    "cloud_train": "dreamlike fantasy illustration, soft clouds, deep blue palette",
    "dragon_lair": "dark fantasy concept art, ember glow, gritty texture",
    "potion_shop": "arcane fantasy illustration, purple fog, glowing accents",
    "space_observatory": "clean sci-fi illustration, cold cyan light, metallic surfaces",
    "desert_caravan": "sun-bleached illustration, warm sand palette, dusty texture",
    "polar_station": "polar sci-fi illustration, ice blue palette, aurora glow",
    "french_kitchen": "french country illustration, creamy palette, soft daylight, fine linework",
    "grid_street": "flat street illustration, warm shop lights, clean outlines",
    "generic": "clean flat illustration, clear shapes, limited palette",
}

PALETTE_PHRASE = {
    "warm_retro": "warm amber and muted sage palette",
    "cold_rain": "deep blue and warm lamp yellow palette",
    "autumn_amber": "amber orange and moss green palette",
    "neon_cyan": "neon cyan and magenta palette",
    "retro_pop": "cream yellow and vermilion palette",
    "ash_gray": "ash gray and warning orange palette",
    "starry_blue": "deep navy and moonlight yellow palette",
    "aqua_deep": "deep teal and bioluminescent green palette",
    "sci_blue": "cold steel blue and cyan glow palette",
    "paper_warm": "paper brown and warm gold palette",
    "neutral": "neutral gray and soft coral palette",
    "arcane_purple": "deep violet and phosphor green palette",
    "polar_ice": "polar ice blue and rescue orange palette",
}

SIZE_WORDS = {
    "L": "large focal element, occupies about one third of the sticker canvas",
    "M": "medium supporting element",
    "S": "small accent element, compact",
}

MATERIAL_WORDS = {
    "和纸": "matte washi paper texture, subtle fiber grain",
    "PET": "glossy transparent PET film, semi-translucent",
    "镭射": "holographic laser film, rainbow iridescent reflection",
    "白墨": "opaque white ink base layer, solid color",
    "亮膜": "full-sheet glossy PET film, high clarity, uniform reflection",
}

FOUR_POSITIVE = (
    "white background, no shadow, die-cut sticker with clear cut edge, "
    "isolated, centered, full subject in frame, consistent line weight, uniform outline"
)

NEGATIVE = (
    "no background scenery, no complex background, no realistic photo, "
    "no drop shadow, no text watermark, no blurry edges, no cropped subject, "
    "no multiple unrelated subjects, no frame border, no grid, no collage, no sticker sheet, no unrequested floor platform, no missing surface patches for other props"
)

# 白底四要素，audit 会逐条检查
REQUIRED_POSITIVE = [
    "white background",
    "no shadow",
    "die-cut sticker with clear cut edge",
]

# 深色场景清单不在这里硬编码：改由主题库的 dark_scene 字段传进来。
# 否则新增主题时两处清单必然漂移（会出现 audit 要求高光、提示词却没加白墨的矛盾）。


def build_style_lock(theme_key: str, palette_key: str) -> dict:
    """The three things every sticker in a set must share to look like one set."""
    return {
        "style": STYLE_WORDS.get(theme_key, STYLE_WORDS["generic"]),
        "palette": PALETTE_PHRASE.get(palette_key, PALETTE_PHRASE["neutral"]),
        "line": "consistent line weight, uniform outline",
    }


def resolve_material(sticker: dict, forced_material: str | None) -> str:
    if forced_material and forced_material != "混合":
        return forced_material
    return sticker.get("material", "和纸")


def needs_white_ink(dark_scene: bool, sticker: dict, material: str) -> bool:
    """Dark scenes need an opaque white base under coloured elements, or colours go muddy."""
    if sticker.get("layer") == "background":
        return material in ("和纸", "PET", "镭射", "亮膜")
    return dark_scene


THEME_EN = {
    "old_street": "an old neighborhood street block",
    "rain_night_study": "a cozy study room on a rainy night",
    "autumn_forest": "an autumn forest clearing",
    "cyber_alley": "a cyberpunk back alley",
    "retro_store": "a retro convenience store",
    "apocalypse_ruins": "post-apocalyptic ruins",
    "star_window": "a windowsill under a starry sky",
    "undersea_lab": "an abandoned undersea laboratory",
    "interstellar_pod": "an interstellar sleeping pod",
    "old_bookstore": "a second-hand bookstore",
    "garden_courtyard": "a classical Chinese courtyard garden",
    "tea_room": "a Chinese tea room",
    "chapel": "a European chapel interior",
    "euro_kitchen": "a European kitchen",
    "mushroom_house": "a fairy-tale mushroom house",
    "winter_town": "a snowy winter town",
    "lighthouse": "a seaside lighthouse",
    "rooftop_night": "a rooftop at night",
    "last_subway": "the last subway car",
    "midnight_diner": "a midnight izakaya diner",
    "flower_shop": "a corner flower shop",
    "cafe_window": "a cafe window seat",
    "classroom": "a school classroom",
    "music_room": "a music practice room",
    "cloud_train": "a train floating above the clouds",
    "dragon_lair": "a dragon lair",
    "potion_shop": "a magic potion shop",
    "space_observatory": "a space station observation deck",
    "desert_caravan": "a desert caravan waystation",
    "polar_station": "a polar research station",
    "french_kitchen": "a French country kitchen",
    "grid_street": "a grid-street block of small shops",
    "generic": "a miniature diorama scene",
}

# 空间类型：锚定图到底画"街景横向"还是"单间竖向"，由主题决定，不再写死
SPACE_TEXT = {
    "street": (
        "one or two-story street frontage, wide horizontal layout, cutaway front wall",
        "一到两层街面，横向长条布局，正面剖开",
    ),
    "room": (
        "a single room, cutaway front wall, two visible walls",
        "单个房间，正面墙剖开，可见两面墙",
    ),
    "structure": (
        "a compact structure on a small base, cutaway front, dollhouse perspective",
        "小底座上的紧凑结构，正面剖开，娃娃屋俯视",
    ),
    "open": (
        "an open scene on a small base, shallow depth, layered foreground and background",
        "小底座上的开放场景，浅景深，前后景分层",
    ),
}

THEME_SPACE = {
    "old_street": "street",
    "grid_street": "street",
    "retro_store": "street",
    "cyber_alley": "street",
    "rooftop_night": "street",
    "midnight_diner": "street",
    "flower_shop": "street",
    "winter_town": "street",
    "rain_night_study": "room",
    "tea_room": "room",
    "euro_kitchen": "room",
    "french_kitchen": "room",
    "cafe_window": "room",
    "classroom": "room",
    "music_room": "room",
    "old_bookstore": "room",
    "potion_shop": "room",
    "chapel": "room",
    "last_subway": "room",
    "garden_courtyard": "open",
    "autumn_forest": "open",
    "star_window": "open",
    "lighthouse": "structure",
    "mushroom_house": "structure",
    "desert_caravan": "structure",
    "polar_station": "structure",
    "undersea_lab": "structure",
    "interstellar_pod": "structure",
    "space_observatory": "structure",
    "cloud_train": "structure",
    "dragon_lair": "structure",
    "generic": "room",
}

# 用途决定锚定图的画幅，避免手账要长条却生成方图
ASPECT_TEXT = {
    "手账": ("wide 3:1 horizontal framing", "横向 3:1 长幅"),
    "咕卡": ("square 1:1 framing", "方形 1:1 画幅"),
    "流麻": ("vertical 4:5 framing", "竖向 4:5 画幅"),
    "立牌": ("vertical 2:3 framing", "竖向 2:3 画幅"),
}

ANCHOR_NEGATIVE = "no watermark, no collage, no grid, no sticker sheet, no inconsistent perspective"
BASE_NEGATIVE = "no furniture, no props, no decorations, no watermark, no collage, no grid, no cast shadow"

REFERENCE_PREFIX = (
    "using the provided image as reference style, "
    "separated individual prop sticker"
)


def build_anchor_prompt(
    theme_key: str, theme_cn: str, palette_key: str, palette: dict, use: str = "手账"
) -> dict:
    """Template A: locks line weight, palette and perspective. Not a usable asset.

    Space type comes from THEME_SPACE (street / room / structure / open) and the
    framing comes from the use (3:1 for journals, 1:1 for cards, etc.), so the
    anchor image never defaults to a two-floor house for a street scene.
    """
    theme_en = THEME_EN.get(theme_key, THEME_EN["generic"])
    palette_en = PALETTE_PHRASE.get(palette_key, PALETTE_PHRASE["neutral"])
    space_en, space_cn = SPACE_TEXT[THEME_SPACE.get(theme_key, "room")]
    aspect_en, aspect_cn = ASPECT_TEXT.get(use, ASPECT_TEXT["手账"])

    positive = (
        f"Create a 2.5D isometric cutaway view of {theme_en}, dollhouse perspective, "
        f"{aspect_en}, {space_en}. Clean sharp dark line-art, flat illustration, "
        f"no gradients, no complex shadows. Color palette: {palette_en}."
    )
    positive_cn = (
        f"创建{theme_cn}的 2.5D 等轴测剖面图，娃娃屋剖开视角，{aspect_cn}，{space_cn}。"
        f"干净锐利的深色轮廓线，扁平化插画，无渐变、无复杂阴影。"
        f"配色：{palette['name']}（主 {palette['main']}，辅 {palette['sub']}，点缀 {palette['accent']}）。"
    )
    return {"positive": positive, "positive_cn": positive_cn, "negative": ANCHOR_NEGATIVE}


def build_base_prompt(theme_key: str, theme_cn: str, palette: dict, use: str = "手账") -> dict:
    """Template C: an empty shell inheriting the actual anchor reference."""
    theme_en = THEME_EN.get(theme_key, THEME_EN["generic"])
    aspect_en, aspect_cn = ASPECT_TEXT.get(use, ASPECT_TEXT["手账"])
    positive = (
        "Using the provided anchor image as reference for style, line weight, palette, camera angle and perspective. "
        f"Create the same empty 2.5D isometric cutaway {theme_en} shell, {aspect_en}: walls, floors, "
        "roof, doors and windows only. Remove all furniture, props and decorations. "
        "Preserve the complete structure and continuous surfaces; do not cut gaps for future props. "
        "Clean sharp line-art, flat color, white background, isolated sticker base, no cast shadow. "
        f"Colors: {palette['main']}, {palette['sub']}, {palette['accent']}."
    )
    positive_cn = (
        f"以提供的锚定图为参考，继承画风、线条、配色、视角和透视，创建同一{theme_cn}的空基底，{aspect_cn}。"
        "只保留墙体、地板、屋顶、门窗，移除全部家具、摆件与装饰。结构完整、表面连续，不为未来小物预留占位洞。"
        f"清晰线稿、平涂、白底、独立基底、无投影。配色：主 {palette['main']}，辅 {palette['sub']}，点缀 {palette['accent']}。"
    )
    return {"positive": positive, "positive_cn": positive_cn, "negative": BASE_NEGATIVE}


def build_prompt(
    sticker: dict,
    theme_key: str,
    palette_key: str,
    forced_material: str | None = None,
    dark_scene: bool = False,
) -> dict:
    material = resolve_material(sticker, forced_material)
    white_ink = needs_white_ink(dark_scene, sticker, material)
    if sticker.get("layer") == "background":
        size_word = "large background panel, edge-to-edge texture, no focal point"
    else:
        size_word = SIZE_WORDS.get(sticker.get("size", "M"), SIZE_WORDS["M"])
    parts = [
        REFERENCE_PREFIX,
        "Only include: " + sticker["en"],
        STYLE_WORDS.get(theme_key, STYLE_WORDS["generic"]),
        PALETTE_PHRASE.get(palette_key, PALETTE_PHRASE["neutral"]),
        MATERIAL_WORDS.get(material, MATERIAL_WORDS["和纸"]),
        size_word,
        FOUR_POSITIVE,
        "inherit the reference camera angle and perspective; complete object with continuous surfaces, including areas later covered by other stickers",
        "do not cut holes for other stickers; do not attach unrequested floor tiles, room fragments or extra props",
    ]
    if white_ink:
        parts.insert(4, "on an opaque white ink base layer")
    positive = ", ".join(part for part in parts if part)
    positive_cn = (
        f"以参考图为风格，独立单件道具贴纸：{sticker['base_name']}。"
        f"只包含本件，继承参考图的线条、配色、视角和透视。干净轮廓线，扁平上色，白底，无阴影，清晰裁切边，主体完整居中。"
        "表面连续，包含后续被覆盖的必要部分，不为其他贴纸扣洞，不附带未要求的地板底座、房间碎片或额外道具。"
    )
    if white_ink:
        positive_cn = positive_cn.replace("白底，", "白底、下方垫不透明白墨，")
    return {
        "material": material,
        "white_ink": white_ink,
        "positive": positive,
        "positive_cn": positive_cn,
        "negative": NEGATIVE,
    }