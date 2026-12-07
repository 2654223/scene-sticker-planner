"""Delivery gate: eleven plan checks. Any issue means the plan is NOT delivered.

Philosophy: a half-valid plan is worse than no plan. If an issue fires, plan.py
exits with code 1 and skips note.md, so nothing unusable gets shipped.
"""

from __future__ import annotations

from common import LAYER_ORDER
from prompt_builder import REQUIRED_POSITIVE

# AI 套话黑名单：命中即扣传播力分
FORBIDDEN_PHRASES = [
    "姐妹们",
    "宝子们",
    "家人们",
    "绝绝子",
    "yyds",
    "谁懂啊",
    "直接封神",
    "无脑冲",
    "闭眼入",
]


def audit(plan: dict, note_text: str = "") -> tuple[bool, list[str], list[str]]:
    issues: list[str] = []
    warns: list[str] = []

    stickers = plan.get("stickers", [])
    meta = plan.get("meta", {})
    palette = plan.get("palette", {})
    layout = plan.get("layout", {})
    total = len(stickers)

    # R01 五类分工组齐全（不是实际图层数量限制）
    layers_present = {s["layer"] for s in stickers}
    if len(layers_present) > 5:
        issues.append(f"R01 层数为 {len(layers_present)}，超过五类分工组；图片图层数量不受此分类上限限制")
    missing_layers = [layer for layer in LAYER_ORDER if layer not in layers_present]
    if missing_layers:
        issues.append(f"R01 缺少图层：{'、'.join(missing_layers)}")

    # R02 每层至少 1 件
    for layer in LAYER_ORDER:
        if not any(s["layer"] == layer for s in stickers):
            issues.append(f"R02 图层「{layer}」为空，分层结构不成立")

    # R03 深色场景必须有 >=2 个高光提亮件
    if meta.get("dark_scene"):
        highlights = [s for s in stickers if s.get("tag") == "highlight"]
        if len(highlights) < 2:
            issues.append(
                f"R03 深色场景只有 {len(highlights)} 个高光件，至少需要 2 个，否则整幅发闷"
            )

    # R04 镭射 + PET 数量占比 <= 30%
    shiny = [s for s in stickers if s.get("material") in ("镭射", "PET", "亮膜")]
    ratio = (len(shiny) / total) if total else 0
    if ratio > 0.30:
        message = (
            f"R04 镭射/PET 占比 {ratio:.0%}（{len(shiny)}/{total}），"
            "超过 30%，会闪到看不清结构"
        )
        if meta.get("forced_material") not in (None, "混合"):
            warns.append(message + "；因用户强制指定材质，仅提示不阻断")
        else:
            issues.append(message)

    # R05 每条提示词必须带白底四要素与关键负面词
    for sticker in stickers:
        prompt = sticker.get("prompt", {})
        positive = prompt.get("positive", "")
        negative = prompt.get("negative", "")
        missing = [item for item in REQUIRED_POSITIVE if item not in positive]
        if missing:
            issues.append(f"R05 {sticker['id']} 提示词缺少：{'、'.join(missing)}")
        for tail in ("no background scenery", "no drop shadow"):
            if tail not in negative:
                issues.append(f"R05 {sticker['id']} 负面词缺少：{tail}")

        for required in ("using the provided image as reference style", "Only include:", "complete object", "do not cut holes for other stickers"):
            if required not in positive:
                issues.append(f"R05 {sticker['id']} 缺少参考图或完整单件约束：{required}")

    # R11 Task descriptions must express a valid anchor -> base -> per-prop workflow.
    jobs = plan.get("generation_jobs", [])
    if len(jobs) != total + 2 or [j.get("kind") for j in jobs[:2]] != ["anchor", "base"]:
        issues.append("R11 生成任务须包含锚定、空基底及逐件配件；它们只是未执行的任务描述")
    seen = set()
    prop_ids = []
    for job in jobs:
        task_id = job.get("id")
        if not task_id or task_id in seen:
            issues.append("R11 生成任务 ID 缺失或重复")
        dependencies = job.get("depends_on", [])
        references = job.get("reference_task_ids", [])
        if not set(dependencies).issubset(seen) or not set(references).issubset(dependencies):
            issues.append(f"R11 {task_id} 的依赖或参考任务不存在，或先后顺序错误")
        if job.get("kind") in ("base", "prop") and references != ["anchor_00"]:
            issues.append(f"R11 {task_id} 没有明确继承锚定图")
        if job.get("kind") == "prop":
            prop_ids.append(job.get("element_id"))
        seen.add(task_id)
    if sorted(str(i) for i in prop_ids) != sorted(str(s["id"]) for s in stickers):
        issues.append("R11 配件任务与元素清单没有一一对应")

    # R06 分层顺序不可颠倒
    z_values = [s.get("z_index", 0) for s in stickers]
    if z_values != sorted(z_values):
        issues.append("R06 贴纸顺序不是从远景到碎件，分层顺序被颠倒")
    if stickers and stickers[0]["layer"] != "background":
        issues.append("R06 最底层不是远景，打底顺序错误")
    if stickers and stickers[-1]["layer"] != "fragments":
        issues.append("R06 最上层不是碎件，收口层错误")

    # R07 必须至少 1 个接缝遮挡件
    seams = [s for s in stickers if s.get("tag") == "seam"]
    if not seams:
        issues.append("R07 没有接缝遮挡件，需要补充接缝处理建议")
    pet_seams = [s for s in seams if s.get("material") == "PET"]
    if pet_seams:
        issues.append(
            "R07 接缝遮挡件不能是 PET（透底遮不住硬线）："
            + "、".join(s["name"] for s in pet_seams)
        )

    # R08 总数落在档位区间内
    profile_range = meta.get("total_range") or [0, 999]
    low, high = profile_range[0], profile_range[1]
    if not (low <= total <= high):
        issues.append(f"R08 贴纸总数 {total} 不在 {meta.get('complexity', '')} 区间 {low}–{high}")

    # R09 主色与点缀色对比度
    contrast = palette.get("contrast")
    if contrast is None or contrast < 2.5:
        issues.append(f"R09 主色与点缀色对比度 {contrast}，低于 2.5，点缀会糊进主色")

    # R10 文案禁用 AI 套话
    hits = [word for word in FORBIDDEN_PHRASES if word in (note_text or "")]
    if hits:
        issues.append(f"R10 文案命中 AI 套话：{'、'.join(hits)}")

    # 非阻断提示
    if layout.get("key") == "suspended" and not meta.get("dark_scene"):
        warns.append("数字流麻在浅色底上可检查不透明衬层，避免透明叠放后颜色发灰")

    return (not issues), issues, warns