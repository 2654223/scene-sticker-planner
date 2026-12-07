"""Layout engine: four composition layouts + seam-covering plan.

Rules come from references/layout_rules.md; keep the two files in sync if you edit one.
"""

from __future__ import annotations

from common import LAYER_CN, LAYER_ORDER, Z_ORDER_CN

USE_TO_LAYOUT = {
    "手账": "strip",
    "咕卡": "window",
    "流麻": "suspended",
    "立牌": "frame",
}

LAYOUTS = {
    "strip": {
        "key": "strip",
        "name": "横向长条造景",
        "ratio": "1:3",
        "canvas": "1080 × 360 px（长条 1:3，手账页/长图）",
        "for_use": "手账",
        "element_size": {"L": "160–260px", "M": "64–112px", "S": "24–48px"},
        "seam_slots": ["1/3 处", "2/3 处"],
        "instructions": [
            "主焦点放在画面左侧 1/3，视野从左边进入",
            "地平线自左下向右上抬 5–10 度，左低右高",
            "右侧 1/4 留白收尾，只用碎件轻点，不放主体",
            "竖向元素（路灯/树干/电线杆）至少 2 根，打破横向单调",
            "左右两端各留 24px 空边，主体不顶到画布边",
        ],
        "notes": [
            "手账页在手机上要一屏看清：透明件不超过 10%，叠太多会糊",
            "长条最容易出现“一条直线接缝”，接缝处必须跨一个元素",
        ],
    },
    "window": {
        "key": "window",
        "name": "方形窗口造景",
        "ratio": "1:1",
        "canvas": "1080 × 1080 px（1:1）",
        "for_use": "咕卡",
        "element_size": {"L": "144–208px", "M": "56–96px", "S": "24–40px"},
        "seam_slots": ["左上角", "右下角"],
        "instructions": [
            "四角三角构图：左上、左下、右上各置一组元素，右下留 1/4 呼吸区",
            "窗口四边各有 2–3 个元素压边，形成“从窗口望出去”的框感",
            "中心区域只放中景，不放最大主体，避免像贴歪",
            "上下用同色系元素呼应，形成视觉闭环",
        ],
        "notes": [
            "方形展示看中央，镭射放边缘比放中心更耐看",
            "压边元素要跨过窗口四角，否则框感立不住",
        ],
    },
    "frame": {
        "key": "frame",
        "name": "立体框造景",
        "ratio": "2:3",
        "canvas": "1200 × 1800 px（2:3）",
        "for_use": "立牌",
        "element_size": {"L": "280–400px", "M": "112–176px", "S": "32–64px"},
        "seam_slots": ["框边内侧", "底部阴影区"],
        "instructions": [
            "背板铺远景，中层放主体与中景配件，前景条压在框边内侧",
            "前景元素尺寸比中景大 20%，远景比中景小 30%，用尺寸差造纵深",
            "框的四角各放一个前景小件，制造“探出框”的错觉",
            "底部留 64–80px 底座阴影区，不铺满、不放主体",
        ],
        "notes": [
            "立牌看的是整体轮廓，主体别超过框宽的 60%",
            "底部阴影区用深一档的辅色收口，立牌才“站得住”",
        ],
    },
    "suspended": {
        "key": "suspended",
        "name": "悬浮流麻造景",
        "ratio": "4:5",
        "canvas": "1080 × 1350 px（4:5，数字流麻/动态壁纸）",
        "for_use": "流麻",
        "element_size": {"L": "120–176px", "M": "48–88px", "S": "20–32px"},
        "seam_slots": ["中部悬浮层", "板内对角"],
        "instructions": [
            "底层铺远景并加白墨，中层悬浮物错落分布，至少 3 处不对称",
            "前景层与中景层留 16–24px 视觉偏移，避免压平",
            "悬浮元素选轻质（气泡/羽毛/光点），不放大块实体",
            "按五类分工组织，每件保留独立图层；检查透明叠加是否影响清晰度",
        ],
        "notes": [
            "叠太多透明层会糊，镭射占比压到 25% 以内",
            "深色底必须垫白墨，否则颜色发灰",
            "边缘留 8px 余量，贴满会顶到画布边",
        ],
    },
}


def build_layout(use: str, stickers: list[dict]) -> tuple[dict, list[str]]:
    """Return (layout, warnings)."""
    key = USE_TO_LAYOUT.get(use, "strip")
    layout = dict(LAYOUTS[key])
    warnings: list[str] = []

    # PET 是透明的，压在接缝上会透底，遮不住硬线 —— 接缝件必须是和纸/白墨
    seams = [
        s for s in stickers if s.get("tag") == "seam" and s.get("material") != "PET"
    ]
    if not seams:
        candidates = [
            s
            for s in stickers
            if s["layer"] in ("foreground", "midground") and s.get("material") != "PET"
        ]
        seams = candidates[:2]
        warnings.append(
            "当前主题没有可用的接缝遮挡件（和纸类），已从前景/中景临时指定；"
            "建议补一个专门跨接缝的和纸元素（藤蔓/电线/烟雾/胶带）"
        )

    slots = list(layout["seam_slots"])
    if seams:
        slot_count = min(len(slots), len(seams))
        if slot_count < len(slots):
            warnings.append(
                f"本套只有 {len(seams)} 个和纸类接缝遮挡件，已把跨接位置从 "
                f"{len(slots)} 处减到 {slot_count} 处；建议补到 {len(slots)} 个，"
                "长条与窗口版式对硬接缝最敏感"
            )
        slots = slots[:slot_count]

    plan_items = []
    for index, slot in enumerate(slots):
        if not seams:
            break
        item = seams[index % len(seams)]
        plan_items.append(
            {
                "slot": slot,
                "sticker_id": item["id"],
                "sticker_name": item["name"],
                "rule": "遮挡件宽度需 ≥ 接缝长度的 1.5 倍，颜色与两侧都不同",
            }
        )
    layout["seam_plan"] = plan_items
    layout["z_order"] = [
        f"{Z_ORDER_CN[i]}：{LAYER_CN[layer]}" for i, layer in enumerate(LAYER_ORDER)
    ]
    return layout, warnings


def element_size_hint(layout: dict, size: str) -> str:
    return layout.get("element_size", {}).get(size, "见版式建议")