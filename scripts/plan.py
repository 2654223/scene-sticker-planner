"""Entry point: theme + use + style -> a complete, audited sticker plan.

Usage:
    python scripts/plan.py --theme 旧街区 --use 手账 --style 复古

Exit codes:
    0 success | 1 audit failed (nothing delivered) | 3 output not writable | 4 knowledge base broken
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from datetime import datetime
from pathlib import Path

from audit import audit
from common import (
    LAYER_CN,
    LAYER_ORDER,
    SkillError,
    canon_theme,
    ensure_out_dir,
    load_reference,
    normalize_complexity,
    normalize_material,
    normalize_use,
    setup_stdout,
    stable_seed,
)
from layout import build_layout, element_size_hint
from palette import guard_contrast, select_palette
from prompt_builder import (  # noqa: E402
    build_anchor_prompt,
    build_base_prompt,
    build_prompt,
    build_style_lock,
)
from theme_engine import build_stickers, ensure_highlights, layer_summary

TAG_CN = {
    "cover": "视觉焦点",
    "seam": "遮接缝",
    "highlight": "高光提亮",
    "texture": "纹理打底",
    "plain": "普通",
}

REUSE_ROWS = [
    ("手账", "横向长条 1080×360", "左低右高、右侧留白、两端留 24px"),
    ("咕卡", "方形窗口 1080×1080", "四角三角构图、右下留白 1/4、四边压边"),
    ("流麻", "悬浮 1080×1350", "前后景 16–24px 偏移、悬浮物不对称、深色垫白墨"),
    ("立牌", "立体框 1200×1800", "三层遮挡、前景放大 20%、底部留 64–80px"),
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="造景贴纸成套策划师：主题 → 五层清单 + 版式 + 配色 + 提示词",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="示例：python scripts/plan.py --theme 雨夜书房 --use 流麻 --style 治愈 --complexity rich",
    )
    parser.add_argument("--theme", default="旧街区", help="主题名或 key，未收录时走泛化模板")
    parser.add_argument("--use", default=None, help="手账 / 咕卡 / 流麻 / 立牌，缺省回退手账")
    parser.add_argument("--style", default=None, help="复古 / 古风 / 西式 / 末日 / 科幻 / 童话 / 治愈")
    parser.add_argument("--complexity", default="standard", help="minimal / standard / rich")
    parser.add_argument("--material", default="混合", help="和纸 / PET / 镭射 / 白墨 / 混合")
    parser.add_argument("--seed", type=int, default=None, help="固定随机种子，保证可复现")
    parser.add_argument("--out", default="out", help="输出目录，默认 ./out")
    parser.add_argument("--json", action="store_true", dest="as_json", help="额外输出 plan.json")
    return parser.parse_args()


def rebalance_materials(stickers: list[dict], limit: float = 0.30) -> list[str]:
    """Keep 镭射/PET within 30% by demoting the least important ones to 和纸."""
    total = len(stickers)
    if not total:
        return []
    max_shiny = max(1, int(total * limit))
    shiny = [s for s in stickers if s.get("material") in ("镭射", "PET")]
    if len(shiny) <= max_shiny:
        return []

    priority = {"highlight": 0, "background": 1, "plain": 2, "seam": 3, "cover": 4}
    ordered = sorted(shiny, key=lambda s: (priority.get(s.get("tag"), 2), s["id"]))
    keep = {id(s) for s in ordered[:max_shiny]}
    demoted = []
    for sticker in shiny:
        if id(sticker) in keep:
            continue
        demoted.append(f"{sticker['id']} {sticker['name']}（{sticker['material']}→和纸）")
        sticker["material"] = "和纸"
    return demoted


def md_table(headers: list[str], rows: list[list[str]]) -> str:
    def cell(value: object) -> str:
        return str(value).replace("|", "／").replace("\n", " ")

    lines = ["| " + " | ".join(headers) + " |", "|" + "|".join(["---"] * len(headers)) + "|"]
    for row in rows:
        lines.append("| " + " | ".join(cell(item) for item in row) + " |")
    return "\n".join(lines)


def fill(template: str, mapping: dict[str, str]) -> str:
    text = template
    for key, value in mapping.items():
        text = text.replace("{{" + key + "}}", value)
    return text


def build_generation_jobs(plan: dict) -> list[dict]:
    """Provider-neutral descriptions only. This function performs no image/API work."""
    meta, palette = plan["meta"], plan["palette"]
    anchor = build_anchor_prompt(meta["theme_key"], meta["theme_name"], meta["palette_key"], palette, meta["use"])
    base = build_base_prompt(meta["theme_key"], meta["theme_name"], palette, meta["use"])
    def job(task_id: str, kind: str, prompt: dict, dependencies: list[str], references: list[str]) -> dict:
        return {"id": task_id, "kind": kind, "depends_on": dependencies, "reference_task_ids": references,
                "prompt_en": prompt["positive"], "prompt_zh": prompt["positive_cn"],
                "negative_prompt": prompt["negative"], "status": "not_executed"}
    jobs = [job("anchor_00", "anchor", anchor, [], []),
            job("base_01", "base", base, ["anchor_00"], ["anchor_00"])]
    for sticker in plan["stickers"]:
        task = job("prop_" + sticker["id"], "prop", sticker["prompt"], ["anchor_00", "base_01"], ["anchor_00"])
        task.update({"element_id": sticker["id"], "element_name": sticker["base_name"]})
        jobs.append(task)
    return jobs


def build_plan(args: argparse.Namespace) -> dict:
    theme_library = load_reference("theme_library.json")
    palette_library = load_reference("palette_library.json")
    element_en = load_reference("element_en.json")

    theme_key, theme, is_generic = canon_theme(theme_library, args.theme)
    use, use_warn = normalize_use(args.use)
    complexity, complexity_warn = normalize_complexity(args.complexity)
    forced_material, material_warn = normalize_material(args.material)

    warnings = [w for w in (use_warn, complexity_warn, material_warn) if w]
    if is_generic:
        warnings.append(
            f"主题「{args.theme}」未收录，已按泛化模板生成，建议补充具体元素后再用于正式提交"
        )

    profiles = palette_library["complexity_profiles"]
    profile = profiles[complexity]
    counts = profile["layer_counts"]

    seed = args.seed if args.seed is not None else stable_seed(
        f"{theme_key}|{use}|{args.style}|{complexity}|{forced_material}"
    )

    stickers = build_stickers(theme, counts, seed, element_en)
    if theme.get("dark_scene"):
        warnings.extend(ensure_highlights(stickers, theme, element_en, minimum=2))
    if forced_material == "混合":
        demoted = rebalance_materials(stickers, limit=0.30)
        if demoted:
            warnings.append(
                f"为满足「镭射/PET ≤ 30%」，已将 {len(demoted)} 件降级为和纸："
                + "、".join(demoted)
            )

    palette_key, palette, palette_notes = select_palette(
        palette_library, theme, args.style, is_generic
    )
    palette, contrast_notes = guard_contrast(palette)
    warnings.extend(palette_notes)
    warnings.extend(contrast_notes)

    style_lock = build_style_lock(theme_key, palette_key)
    for sticker in stickers:
        sticker["prompt"] = build_prompt(
            sticker,
            theme_key,
            palette_key,
            forced_material,
            dark_scene=bool(theme.get("dark_scene")),
        )
        sticker["style_lock"] = style_lock
        sticker["material"] = sticker["prompt"]["material"]

    layout, layout_warnings = build_layout(use, stickers)
    warnings.extend(layout_warnings)

    theme_name = theme.get("name", "泛化主题") if not is_generic else (
        f"{args.theme}（未收录）" if args.theme else "泛化主题"
    )

    meta = {
        "theme_key": theme_key,
        "library_version": theme_library.get("version", ""),
        "theme_name": theme_name,
        "requested_theme": args.theme,
        "is_generic": is_generic,
        "use": use,
        "layout_key": layout["key"],
        "layout_name": layout["name"],
        "style": args.style or (theme.get("style_tags") or ["通用"])[0],
        "complexity": complexity,
        "complexity_name": profile["name"],
        "total_range": profile["total_range"],
        "seed": seed,
        "dark_scene": bool(theme.get("dark_scene")),
        "palette_key": palette_key,
        "forced_material": forced_material,
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total": len(stickers),
    }

    plan = {
        "meta": meta,
        "palette": palette,
        "layout": layout,
        "stickers": stickers,
        "warnings": warnings,
        "theme_mood": theme.get("mood", ""),
        "material_bias": palette.get("material_bias", []),
        "delivery": {"artifact_type": "prompt_plan", "images_generated": False, "api_requests_sent": False,
                     "reference_policy": "User adapter must attach actual images from reference_task_ids; task IDs are not URLs."},
    }
    plan["generation_jobs"] = build_generation_jobs(plan)
    return plan


def render_note(plan: dict, template: str) -> str:
    meta = plan["meta"]
    stickers = plan["stickers"]
    palette = plan["palette"]
    layout = plan["layout"]
    summary = {row["layer"]: row for row in layer_summary(stickers)}

    def names(layer: str, limit: int = 6) -> str:
        items = summary[layer]["names"]
        head = "、".join(items[:limit])
        return head + ("等" if len(items) > limit else "")

    white_ink_line = (
        "深色底可在彩色元素下用不透明浅色衬层，避免颜色发灰。"
        if meta["dark_scene"]
        else "浅色底先检查元素的边缘和对比度；这里的材质只是视觉效果。"
    )
    seam_names = "、".join(item["sticker_name"] for item in layout.get("seam_plan", [])) or "前景装饰件"

    use_tag = {"手账": "手账排版", "咕卡": "咕卡", "流麻": "流麻造景", "立牌": "桌面立牌"}
    tags = ["造景贴纸", "贴纸拼贴", "手账", use_tag.get(meta["use"], "手账"), "贴纸排版"]
    seen, tag_list = set(), []
    for tag in tags:
        if tag not in seen:
            seen.add(tag)
            tag_list.append(tag)

    title = f"{meta['theme_name']}造景贴纸｜{meta['use']}一套配齐"
    body = "\n".join(
        [
            f"想做{meta['theme_name']}的{meta['use']}造景，先把这套贴纸配齐。",
            "",
            f"方案拟生成 {len(stickers)} 件配件，另准备空基底；按五类分工：",
            f"- 远景 {summary['background']['count']} 张：{names('background')}",
            f"- 中景 {summary['midground']['count']} 张：{names('midground')}",
            f"- 主体 {summary['subject']['count']} 张：{names('subject')}",
            f"- 前景 {summary['foreground']['count']} 张：{names('foreground')}",
            f"- 碎件 {summary['fragments']['count']} 张：{names('fragments')}",
            "",
            "分层顺序固定：远景 → 中景 → 主体 → 前景 → 碎件。",
            f"接缝交给{seam_names}跨过去，宽度留到接缝的 1.5 倍，硬线就没了。",
            "",
            f"配色是{palette['name']}：主色 {palette['main']}，辅色 {palette['sub']}，"
            f"点缀 {palette['accent']}。{palette['light']}。",
            white_ink_line,
            "",
            f"版式按{layout['name']}（{layout['ratio']}）来：{layout['instructions'][0]}。",
            "提示词已整理为锚定图、空基底和逐件配件；图片由自己接工具或 API 生成，之后再检查边缘并按需去背景。",
            "",
            "先用同一参考图试几件，确认画风和比例后再分批继续。",
        ]
    )
    return fill(template, {"TITLE": title, "BODY": body, "TAGS": " ".join(f"#{tag}" for tag in tag_list)})


def render_delivery_section(plan: dict) -> str:
    """Digital asset specs: canvas, layers, export, naming. No printing specs."""
    meta = plan["meta"]
    canvas = {
        "手账": "1080 × 360 px（3:1，横向长条）",
        "咕卡": "1080 × 1080 px（1:1）",
        "流麻": "1080 × 1350 px（4:5）",
        "立牌": "1200 × 1800 px（2:3）",
    }.get(meta["use"], "1080 × 1440 px")

    rows = [
        ["画布", canvas],
        ["分辨率", "144 ppi 起步；需要放大看细节用 300 ppi"],
        ["背景", "透明（PNG-24 保留 alpha）；发布前再决定铺不铺底"],
        ["图层", "01_base / 02_mid / 03_subject / 04_front / 05_frag 为分工组，每件保留独立图层"],
        ["单件导出", "长边 512–1024 px，透明底，边缘留 2–4 px 白边更像贴纸"],
        ["基底导出", "长边 1536–2048 px，占画布 70%–90%"],
        ["命名", "层号_序号_名称.png，如 03_01_old-lamp.png"],
        ["目录", "assets/01_base … 05_frag；另存 canvas.psd 或 canvas.procreate"],
        ["工具", "Procreate / Photoshop / 剪映 / 稿定，都能直接吃 PNG 透明层"],
        ["可编辑", "保留图层与蒙版，不拼合，方便删减、换色、重排"],
    ]
    lines = [
        "以下仅为用户后续自行生成、去背景和拼贴时的参数建议；本 Skill 不交付这些 PNG、PSD 或素材目录。",
        "",
        md_table(["项目", "建议"], rows),
    ]
    return "\n".join(lines)


def render_generation_section(plan: dict, kind: str) -> str:
    task = next(job for job in plan["generation_jobs"] if job["kind"] == kind)
    note = ("这张只锁风格，不拿来抠图或直接拼贴。先由用户自行生成，再把实际结果作为后续参考图。"
            if kind == "anchor" else "实际附上锚定图，只保留空结构；不要带入家具，也不要预挖配件形状的洞。")
    return "\n".join([note, "", f"- 英文：{task['prompt_en']}", f"- 中文：{task['prompt_zh']}",
                       f"- 负面词：{task['negative_prompt']}", "",
                       "生成步骤和参考图依赖已写入可选 plan.json 的 generation_jobs；任务尚未执行。"])


def render_paste_section(plan: dict) -> str:
    """On-screen assembly steps plus the mistakes that ruin a digital set."""
    return "\n".join(
        [
            "### 导入顺序",
            "",
            "1. 新建画布（尺寸见上一节），背景保持透明",
            "2. 导入 01_base，缩放到 70%–90%，居中偏下",
            "3. 按 02_mid → 03_subject → 04_front → 05_frag 逐层导入，每层建一个组",
            "4. 每件先按桌面、窗台或地面等承载位置定落点，再按同一场景的参照物微调大小",
            "5. 每张贴纸保留完整表面，后来图层覆盖前者；不要为上层小物删除桌面或柜面的像素",
            "6. 接缝用 05_frag 的元素横跨过去，宽度留到接缝的 1.5 倍",
            "7. 导出 PNG（透明存档）+ JPG（发布用）",
            "",
            "### 五条避坑",
            "",
            "1. 不要一条提示词生成整套：物件会粘连，抠不开",
            "2. 不要丢参考图：每件都带，否则画风逐件漂移",
            "3. 不要合并图层：合并后不能局部删减、换色",
            "4. 不要用带阴影的图：阴影会被一起抠进去，边缘发脏",
            "5. 不要一次求完美：最终拼贴可能与锚定图有出入，预留检查、修边和微调",
            "",
            "### 局部修改指令（生成后仍可改）",
            "",
            "```",
            "Remove the staircase. Keep all other walls, floor, roof, doors and windows unchanged. Preserve camera angle, perspective, palette and line weight.",
            "去掉楼梯，其余墙体、地板、屋顶、门窗不变；保持视角、透视、配色与线条。也可把目标替换为去掉二层。",
            "```",
            "",
            "### 用户生成图片后的自建目录（建议；并非本 Skill 交付物）",
            "",
            "```",
            "my-scene/",
            "├── canvas.psd            最终拼贴（保留图层）",
            "└── assets/",
            "    ├── 01_base/*.png     空基底",
            "    ├── 02_mid/*.png      中景配件",
            "    ├── 03_subject/*.png  主体",
            "    ├── 04_front/*.png    前景",
            "    └── 05_frag/*.png     碎件",
            "```",
        ]
    )


def render_plan(plan: dict, template: str) -> str:
    meta = plan["meta"]
    stickers = plan["stickers"]
    palette = plan["palette"]
    layout = plan["layout"]
    audit_info = plan["audit"]

    summary_rows = [
        ["主题", f"{meta['theme_name']}（{meta['theme_key']}）"],
        ["用途 / 版式", f"{meta['use']} / {meta['layout_name']}（{layout['ratio']}）"],
        ["复杂度", f"{meta['complexity_name']}（{meta['complexity']}）"],
        ["配件任务数", f"{len(stickers)} 件（另有空基底；锚定图不计为贴纸）"],
        ["配色", f"{palette['name']} ｜ 主 {palette['main']} / 辅 {palette['sub']} / 点缀 {palette['accent']}"],
        ["光影", palette["light"]],
        ["材质倾向", "、".join(plan["material_bias"]) or "和纸为主"],
        ["随机种子", str(meta["seed"])],
        ["自检", f"{'通过' if audit_info['passed'] else '未通过'}（{len(audit_info['issues'])} 个问题）"],
    ]

    palette_section = "\n".join(
        [
            md_table(
                ["角色", "色值", "用法"],
                [
                    ["主色 main", palette["main"], "主体与大面积结构"],
                    ["辅色 sub", palette["sub"], "远景压淡、打底过渡"],
                    ["点缀 accent", palette["accent"], "只用于小碎件与高光，不超过 10% 面积"],
                ],
            ),
            "",
            f"- 光影：{palette['light']}",
            f"- 阴影：{palette['shadow']}",
            f"- 主色/点缀色对比度：**{palette.get('contrast')}**（协议要求 ≥ 2.5）",
            f"- 配色提示：{palette.get('note', '')}",
        ]
    )

    layer_chunks: list[str] = []
    for row in layer_summary(stickers):
        items = [s for s in stickers if s["layer"] == row["layer"]]
        layer_chunks.append(f"### {row['layer_cn']}（{row['layer']}）· {row['count']} 件")
        layer_chunks.append("")
        layer_chunks.append(
            md_table(
                ["编号", "名称", "尺寸档", "建议尺寸", "材质", "作用"],
                [
                    [
                        s["id"],
                        s["name"],
                        s["size"],
                        element_size_hint(layout, s["size"]),
                        s["material"],
                        TAG_CN.get(s["tag"], s["tag"]),
                    ]
                    for s in items
                ],
            )
        )
        layer_chunks.append("")

    zorder_section = "\n".join(f"{index}. {line}" for index, line in enumerate(layout["z_order"], start=1))

    seam_rows = [
        [item["slot"], item["sticker_id"], item["sticker_name"], item["rule"]]
        for item in layout.get("seam_plan", [])
    ]
    seam_section = md_table(["跨接位置", "用哪张", "名称", "规则"], seam_rows) if seam_rows else "（无）"

    layout_section = "\n".join(
        [
            f"- 成品比例：**{layout['ratio']}**",
            f"- 画布建议：{layout['canvas']}",
            "",
            "**排版指令**",
            "",
            *[f"{index}. {line}" for index, line in enumerate(layout["instructions"], start=1)],
            "",
            "**这个版式的注意点**",
            "",
            *[f"- {line}" for line in layout["notes"]],
        ]
    )

    tips: list[str] = []
    if meta["dark_scene"]:
        tips.append("深色场景：所有彩色元素下方先铺白墨，否则颜色发灰、流麻还会透板。")
    shiny_count = len([s for s in stickers if s["material"] in ("镭射", "PET", "亮膜")])
    tips.append(
        f"质感配比：当前镭射/透明件 {shiny_count} 件，占 {shiny_count / len(stickers):.0%}，上限 30%。"
    )
    tips.append("镭射只做点缀，单块面积不超过全画面 1/10；两块镭射之间要有哑光材质隔开。")
    tips.append("PET 不可用于遮挡接缝（透底遮不住），接缝遮挡必须用和纸。")
    tips.append("五层是五类分工组，不是图片图层上限；每件独立、完整保留，通过覆盖形成遮挡。")
    tips.extend(f"- {line}" for line in layout["notes"])
    for warning in plan["warnings"]:
        tips.append(f"注意：{warning}")

    prompt_chunks: list[str] = []
    for row in layer_summary(stickers):
        items = [s for s in stickers if s["layer"] == row["layer"]]
        prompt_chunks.append(f"### {row['layer_cn']}（{row['count']} 张）")
        prompt_chunks.append("")
        for sticker in items:
            flags = " ＋白墨底" if sticker["prompt"]["white_ink"] else ""
            prompt_chunks.append(
                f"**{sticker['id']} {sticker['name']}** ｜ {sticker['size']} ｜ "
                f"{sticker['prompt']['material']}{flags}"
            )
            prompt_chunks.append("")
            prompt_chunks.append("> 英文：" + sticker["prompt"]["positive"])
            prompt_chunks.append(">")
            prompt_chunks.append("> 中文：" + sticker["prompt"]["positive_cn"])
            prompt_chunks.append(">")
            prompt_chunks.append("> 负面：" + sticker["prompt"]["negative"])
            prompt_chunks.append("")
    prompt_section = "\n".join(prompt_chunks).strip()

    if audit_info["passed"]:
        banner = "> 文字方案自检通过（11/11）；图片尚未生成，出图后仍需检查。"
    else:
        banner = "> 自检结果：未通过，本方案不交付，`note.md` 不会生成。问题见第九节。"

    audit_lines = []
    if audit_info["passed"]:
        audit_lines.append("11 项文字方案检查通过：分工组、分层顺序、深色高光、材质占比、提示词完整性、接缝建议、数量、对比度、文案与生成任务依赖；不代表图像效果已验收。")
    for issue in audit_info["issues"]:
        audit_lines.append(f"- 问题：{issue}")
    for warning in audit_info["warnings"]:
        audit_lines.append(f"- 提示：{warning}")
    audit_section = "\n".join(audit_lines)

    reuse_section = md_table(
        ["换成这个用途", "版式会变成", "关键变化"],
        [[use, layout_name, diff] for use, layout_name, diff in REUSE_ROWS],
    )

    footer = "\n".join(
        [
            f"生成时间：{meta['generated_at']} ｜ seed：{meta['seed']} ｜ 主题库：theme_library.json v{meta.get('library_version', '')}",
            "",
            "复现命令：",
            "",
            "```bash",
            f"python scripts/plan.py --theme {meta['requested_theme']} --use {meta['use']} "
            f"--style {meta['style']} --complexity {meta['complexity']} --seed {meta['seed']}",
            "```",
            "",
            "本方案只输出清单、版式与提示词，不生成图片、不调用绘图 API；配色与版式来自规则库，可解释、可复现。",
        ]
    )

    return fill(
        template,
        {
            "TITLE": f"{meta['theme_name']} · {meta['use']}造景贴纸方案",
            "SUBTITLE": f"{meta['theme_name']} ｜ {meta['use']} ｜ {meta['style']} ｜ "
            f"{meta['complexity_name']} ｜ {len(stickers)} 张 ｜ seed {meta['seed']}",
            "AUDIT_BANNER": banner,
            "SUMMARY_TABLE": md_table(["项目", "内容"], summary_rows),
            "PALETTE_SECTION": palette_section,
            "LAYER_SECTION": "\n".join(layer_chunks).strip(),
            "ZORDER_SECTION": zorder_section,
            "SEAM_SECTION": seam_section,
            "LAYOUT_NAME": layout["name"],
            "LAYOUT_SECTION": layout_section,
            "ANCHOR_SECTION": render_generation_section(plan, "anchor"),
            "BASE_SECTION": render_generation_section(plan, "base"),
            "DELIVERY_SECTION": render_delivery_section(plan),
            "PASTE_SECTION": render_paste_section(plan),
            "TIPS_SECTION": "\n".join(f"- {tip}" if not tip.startswith("- ") else tip for tip in tips),
            "PROMPT_SECTION": prompt_section,
            "AUDIT_SECTION": audit_section,
            "REUSE_SECTION": reuse_section,
            "FOOTER": footer,
        },
    )


def write_outputs(plan: dict, out_dir: Path, plan_md: str, note_md: str, as_json: bool) -> list[Path]:
    written: list[Path] = []

    plan_path = out_dir / "plan.md"
    plan_path.write_text(plan_md, encoding="utf-8")
    written.append(plan_path)

    csv_path = out_dir / "stickers.csv"
    with csv_path.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(
            ["编号", "图层", "名称", "尺寸档", "建议尺寸", "质感", "白墨底", "作用", "提示词(英)", "提示词(中)", "负面词"]
        )
        for sticker in plan["stickers"]:
            writer.writerow(
                [
                    sticker["id"],
                    sticker["layer_cn"],
                    sticker["name"],
                    sticker["size"],
                    element_size_hint(plan["layout"], sticker["size"]),
                    sticker["prompt"]["material"],
                    "需要" if sticker["prompt"]["white_ink"] else "不需要",
                    TAG_CN.get(sticker["tag"], sticker["tag"]),
                    sticker["prompt"]["positive"],
                    sticker["prompt"]["positive_cn"],
                    sticker["prompt"]["negative"],
                ]
            )
    written.append(csv_path)

    if plan["audit"]["passed"] and note_md:
        note_path = out_dir / "note.md"
        note_path.write_text(note_md, encoding="utf-8")
        written.append(note_path)

    if as_json:
        json_path = out_dir / "plan.json"
        json_path.write_text(
            json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        written.append(json_path)

    return written


def main() -> int:
    setup_stdout()
    args = parse_args()
    out_dir = Path(args.out).expanduser()

    try:
        plan = build_plan(args)
        ensure_out_dir(out_dir)

        templates = Path(__file__).resolve().parent.parent / "templates"
        plan_template = (templates / "plan_template.md").read_text(encoding="utf-8")
        note_template = (templates / "note_template.md").read_text(encoding="utf-8")

        note_md = render_note(plan, note_template)
        passed, issues, warns = audit(plan, note_md)
        plan["audit"] = {"passed": passed, "issues": issues, "warnings": warns}

        plan_md = render_plan(plan, plan_template)
        written = write_outputs(plan, out_dir, plan_md, note_md, args.as_json)

        meta = plan["meta"]
        print(
            f"[{'OK' if passed else 'FAIL'}] 主题={meta['theme_name']} 用途={meta['use']} "
            f"版式={meta['layout_name']} 数量={len(plan['stickers'])} "
            f"自检={'通过' if passed else '未通过'}"
        )
        for path in written:
            print(f"  - {path}")
        if not passed:
            print("  未通过的问题：")
            for issue in issues:
                print(f"   ! {issue}")
            print("  已生成 plan.md 但跳过 note.md，修好规则后再交付。")
            return 1
        for warning in warns:
            print(f"  警告：{warning}")
        return 0

    except SkillError as exc:
        print(f"[ERROR] {exc.message}", file=sys.stderr)
        return exc.code
    except OSError as exc:
        print(f"[ERROR] 文件读写失败：{exc}", file=sys.stderr)
        return 3


if __name__ == "__main__":
    raise SystemExit(main())