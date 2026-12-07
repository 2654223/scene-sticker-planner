"""Palette selection and WCAG-style contrast guard.

The guard matters because the audit rule requires main/accent contrast >= 2.5;
instead of failing the whole run for a slightly weak accent, we nudge the accent
towards white or black until the rule passes, and report what was changed.
"""

from __future__ import annotations

from common import SkillError

TARGET_CONTRAST = 2.5
WHITE = "#FFFFFF"
BLACK = "#000000"


def _rgb(hex_color: str) -> tuple[int, int, int]:
    raw = hex_color.strip().lstrip("#")
    if len(raw) == 3:
        raw = "".join(ch * 2 for ch in raw)
    if len(raw) != 6:
        raise SkillError(2, f"非法颜色值：{hex_color}")
    return int(raw[0:2], 16), int(raw[2:4], 16), int(raw[4:6], 16)


def _to_hex(rgb: tuple[int, int, int]) -> str:
    return "#%02X%02X%02X" % tuple(max(0, min(255, int(round(c)))) for c in rgb)


def relative_luminance(hex_color: str) -> float:
    def channel(value: int) -> float:
        c = value / 255.0
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = _rgb(hex_color)
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def contrast_ratio(a: str, b: str) -> float:
    la, lb = relative_luminance(a), relative_luminance(b)
    lighter, darker = max(la, lb), min(la, lb)
    return round((lighter + 0.05) / (darker + 0.05), 3)


def _blend(hex_color: str, target: str, ratio: float) -> str:
    r1, g1, b1 = _rgb(hex_color)
    r2, g2, b2 = _rgb(target)
    return _to_hex(
        (
            r1 + (r2 - r1) * ratio,
            g1 + (g2 - g1) * ratio,
            b1 + (b2 - b1) * ratio,
        )
    )


def select_palette(
    palettes: dict,
    theme: dict,
    style: str | None,
    is_generic: bool = False,
) -> tuple[str, dict, list[str]]:
    """A known theme keeps its own palette; --style only decides for generic themes.

    Rationale: overriding "复古便利店" (retro pop yellow/red) with the generic
    "复古" palette (warm brown) would erase the theme's identity, which hurts the
    scene-authenticity score.
    """
    notes: list[str] = []
    key = theme.get("default_palette", "neutral")
    style_map = palettes.get("style_map", {})
    mapped = style_map.get(style) if style else None

    if style and mapped and mapped != key:
        if is_generic:
            notes.append(f"泛化主题按风格「{style}」选用配色：{key} → {mapped}")
            key = mapped
        else:
            notes.append(
                f"主题自带配色 {key} 更贴合主题，未采用风格「{style}」的 {mapped}"
            )
    elif style and style not in style_map:
        notes.append(f"风格「{style}」未收录，沿用主题默认配色")

    table = palettes.get("palettes", {})
    if key not in table:
        notes.append(f"配色 {key} 缺失，回退中性配色")
        key = "neutral"
    return key, dict(table[key]), notes


def guard_contrast(palette: dict, target: float = TARGET_CONTRAST) -> tuple[dict, list[str]]:
    """Ensure main vs accent contrast >= target by nudging the accent."""
    adjusted = dict(palette)
    notes: list[str] = []
    main = adjusted.get("main", "#6B6B6B")
    accent = adjusted.get("accent", "#E07A5F")
    if contrast_ratio(main, accent) >= target:
        adjusted["contrast"] = contrast_ratio(main, accent)
        return adjusted, notes

    # 沿点缀色原本的明暗方向推，而不是一律提亮：
    # 否则深色点缀会被推到近白，和辅色撞在一起，配色方案实质被破坏。
    main_lum = relative_luminance(main)
    accent_lum = relative_luminance(accent)
    anchor = BLACK if accent_lum <= main_lum else WHITE
    original = accent
    for step in range(1, 21):
        accent = _blend(original, anchor, min(1.0, step * 0.08))
        if contrast_ratio(main, accent) >= target:
            break
    else:
        accent = anchor

    notes.append(
        f"点缀色对比度不足，已从 {original} 调整为 {accent}"
        f"（主色 {main}，对比度 {contrast_ratio(main, accent)}）"
    )
    adjusted["accent"] = accent
    adjusted["contrast"] = contrast_ratio(main, accent)
    return adjusted, notes