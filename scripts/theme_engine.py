"""Theme engine: deterministic sampling of the five layers.

Same (theme, complexity, seed) always produces the same sticker set,
so screenshots and acceptance tests stay reproducible.
"""

from __future__ import annotations

import random

from common import LAYER_ABBR, LAYER_CN, LAYER_ORDER


def _pick(pool: list[dict], count: int, rng: random.Random) -> list[dict]:
    """Sample without replacement; if the pool is too small, cycle with a variant suffix."""
    if not pool:
        return []
    if count <= len(pool):
        return list(rng.sample(pool, count))
    picked: list[dict] = list(pool)
    for index in range(count - len(pool)):
        source = pool[index % len(pool)]
        variant = dict(source)
        variant["variant"] = index // len(pool) + 2
        picked.append(variant)
    return picked


def build_stickers(theme: dict, counts: dict, seed: int, element_en: dict) -> list[dict]:
    """Return stickers ordered from the bottom layer to the top layer."""
    stickers: list[dict] = []
    for layer_index, layer in enumerate(LAYER_ORDER):
        pool = theme.get("layers", {}).get(layer, [])
        rng = random.Random(seed * 31 + layer_index * 7919)
        picked = _pick(pool, int(counts.get(layer, 1)), rng)
        for item_index, source in enumerate(picked, start=1):
            name = source["name"]
            variant = source.get("variant")
            display_name = name if not variant else f"{name}·第{variant}件"
            english = element_en.get(name, f"a single {name} sticker element")
            if variant:
                english = f"{english} (variant {variant})"
            stickers.append(
                {
                    "id": f"{LAYER_ABBR[layer]}-{item_index:02d}",
                    "layer": layer,
                    "layer_cn": LAYER_CN[layer],
                    "name": display_name,
                    "base_name": name,
                    "en": english,
                    "size": source.get("size", "M"),
                    "tag": source.get("tag", "plain"),
                    "material": source.get("material_hint", "和纸"),
                    "z_index": layer_index + 1,
                }
            )
    return stickers


def ensure_highlights(
    stickers: list[dict], theme: dict, element_en: dict, minimum: int = 2
) -> list[str]:
    """Dark themes must keep >=2 highlight stickers after random sampling.

    Sampling can legitimately miss every highlight element, which would fail the
    R03 audit rule. Fix it at the sampling layer instead of hand-editing themes:
    swap a plain sticker in the same layer for an unused highlight element.
    """
    notes: list[str] = []

    def highlight_count() -> int:
        return sum(1 for s in stickers if s.get("tag") == "highlight")

    used = {s.get("base_name", s["name"]) for s in stickers}
    for layer in ("fragments", "midground", "foreground", "subject", "background"):
        for item in theme.get("layers", {}).get(layer, []):
            if highlight_count() >= minimum:
                return notes
            if item.get("tag") != "highlight" or item.get("name") in used:
                continue
            target = next(
                (s for s in stickers if s["layer"] == layer and s.get("tag") == "plain"),
                None,
            )
            if target is None:
                continue
            previous = target["name"]
            target.update(
                {
                    "name": item["name"],
                    "base_name": item["name"],
                    "en": element_en.get(
                        item["name"], f"a single {item['name']} sticker element"
                    ),
                    "size": item.get("size", "S"),
                    "tag": "highlight",
                    "material": item.get("material_hint", "和纸"),
                }
            )
            used.add(item["name"])
            notes.append(
                f"深色场景抽样后高光件不足，已把「{previous}」替换为「{item['name']}」补足提亮"
            )

    if highlight_count() < minimum:
        notes.append(
            f"主题内可用高光元素不足，当前仅 {highlight_count()} 个，建议给主题库补 1–2 个光效元素"
        )
    return notes


def layer_summary(stickers: list[dict]) -> list[dict]:
    """Per-layer counts in bottom-to-top order, for the plan tables."""
    summary: list[dict] = []
    for layer_index, layer in enumerate(LAYER_ORDER):
        items = [s for s in stickers if s["layer"] == layer]
        summary.append(
            {
                "layer": layer,
                "layer_cn": LAYER_CN[layer],
                "z_index": layer_index + 1,
                "count": len(items),
                "names": [s["name"] for s in items],
            }
        )
    return summary