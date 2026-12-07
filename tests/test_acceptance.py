"""Acceptance tests: 14 scenarios, run the real CLI end to end.

Run:
    python tests/test_acceptance.py

Every test invokes scripts/plan.py in a subprocess and inspects the real
plan.md / stickers.csv / note.md / plan.json, not internal functions.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "plan.py"

REQUIRED_POSITIVE = [
    "white background",
    "no shadow",
    "die-cut sticker with clear cut edge",
]
FORBIDDEN_IN_NOTE = ["姐妹们", "宝子们", "家人们", "绝绝子", "yyds", "谁懂啊", "直接封神"]


def decode(raw: bytes) -> str:
    for encoding in ("utf-8", "gbk", "cp936"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="replace")


class AcceptanceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.tmp = Path(tempfile.mkdtemp(prefix="ssp-acceptance-"))

    @classmethod
    def tearDownClass(cls) -> None:
        shutil.rmtree(cls.tmp, ignore_errors=True)

    # ---------- helpers ----------

    def build(self, name: str, *args: str) -> tuple[subprocess.CompletedProcess, Path]:
        out_dir = self.tmp / name
        env = dict(os.environ)
        env.pop("PYTHONIOENCODING", None)  # let the child use the console locale
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), *args, "--out", str(out_dir), "--json"],
            cwd=str(ROOT),
            capture_output=True,
            env=env,
        )
        return proc, out_dir

    def load(self, out_dir: Path) -> dict:
        return json.loads((out_dir / "plan.json").read_text(encoding="utf-8"))

    def assert_ok(self, proc: subprocess.CompletedProcess) -> None:
        self.assertEqual(proc.returncode, 0, msg=decode(proc.stdout) + decode(proc.stderr))

    # ---------- 1 normal ----------

    def test_01_normal_plan_is_complete(self) -> None:
        proc, out = self.build(
            "normal", "--theme", "旧街区", "--use", "手账", "--style", "复古", "--seed", "42"
        )
        self.assert_ok(proc)
        for filename in ("plan.md", "stickers.csv", "note.md", "plan.json"):
            self.assertTrue((out / filename).is_file(), filename)

        plan = self.load(out)
        self.assertEqual(plan["meta"]["total"], 16)
        self.assertEqual(plan["audit"]["passed"], True)

        plan_md = (out / "plan.md").read_text(encoding="utf-8")
        for section in ("五层贴纸清单", "分层顺序", "接缝遮挡方案", "逐件素材提示词", "电子制作参数建议", "电子拼贴操作"):
            self.assertIn(section, plan_md)
        self.assertNotIn("{{", plan_md)

        note = (out / "note.md").read_text(encoding="utf-8")
        self.assertIn("分层顺序固定", note)
        for word in FORBIDDEN_IN_NOTE:
            self.assertNotIn(word, note)

    # ---------- 2 dark scene / suspended ----------

    def test_02_dark_scene_has_white_ink_and_highlights(self) -> None:
        proc, out = self.build(
            "dark", "--theme", "雨夜书房", "--use", "流麻", "--style", "治愈",
            "--complexity", "rich", "--seed", "7",
        )
        self.assert_ok(proc)
        plan = self.load(out)
        self.assertEqual(plan["meta"]["layout_key"], "suspended")
        self.assertTrue(plan["meta"]["dark_scene"])

        highlights = [s for s in plan["stickers"] if s["tag"] == "highlight"]
        self.assertGreaterEqual(len(highlights), 2)

        plan_md = (out / "plan.md").read_text(encoding="utf-8")
        self.assertIn("白墨", plan_md)
        self.assertIn("视觉偏移", plan_md)  # 流麻专属规则
        self.assertTrue(any(s["prompt"]["white_ink"] for s in plan["stickers"]))

    # ---------- 3 minimal vs rich ----------

    def test_03_minimal_and_rich_scale_apart(self) -> None:
        proc_min, out_min = self.build(
            "min", "--theme", "秋日森林", "--use", "手账", "--complexity", "minimal", "--seed", "5"
        )
        proc_rich, out_rich = self.build(
            "rich", "--theme", "秋日森林", "--use", "手账", "--complexity", "rich", "--seed", "5"
        )
        self.assert_ok(proc_min)
        self.assert_ok(proc_rich)
        total_min = self.load(out_min)["meta"]["total"]
        total_rich = self.load(out_rich)["meta"]["total"]
        self.assertGreaterEqual(total_min, 8)
        self.assertLessEqual(total_min, 14)
        self.assertGreaterEqual(total_rich, 25)
        self.assertGreaterEqual(total_rich, total_min * 2)

    # ---------- 4 material cap ----------

    def test_04_shiny_material_within_30_percent(self) -> None:
        proc, out = self.build(
            "cap", "--theme", "赛博小巷", "--use", "咕卡", "--complexity", "rich", "--seed", "9"
        )
        self.assert_ok(proc)
        plan = self.load(out)
        stickers = plan["stickers"]
        shiny = [s for s in stickers if s["material"] in ("镭射", "PET")]
        ratio = len(shiny) / len(stickers)
        self.assertLessEqual(ratio, 0.30, f"镭射/PET 占比 {ratio:.0%} 超过 30%")

    # ---------- 5 seam must not be PET ----------

    def test_05_seam_cover_is_never_pet(self) -> None:
        proc, out = self.build(
            "seam", "--theme", "旧街区", "--use", "手账", "--seed", "42"
        )
        self.assert_ok(proc)
        plan = self.load(out)
        by_id = {s["id"]: s for s in plan["stickers"]}
        seams = plan["layout"]["seam_plan"]
        self.assertGreaterEqual(len(seams), 1)
        for seam in seams:
            material = by_id[seam["sticker_id"]]["material"]
            self.assertNotEqual(material, "PET", f"{seam['sticker_name']} 是 PET，透底遮不住接缝")

    # ---------- 6 unknown theme falls back ----------

    def test_06_unknown_theme_uses_generic_without_crash(self) -> None:
        proc, out = self.build(
            "unknown", "--theme", "火星地铁站", "--use", "立牌", "--complexity", "minimal"
        )
        self.assert_ok(proc)
        plan = self.load(out)
        self.assertEqual(plan["meta"]["theme_key"], "generic")
        plan_md = (out / "plan.md").read_text(encoding="utf-8")
        self.assertIn("未收录", plan_md)
        self.assertTrue(any("泛化" in w for w in plan["warnings"]))

    # ---------- 7 only theme given ----------

    def test_07_theme_only_uses_defaults(self) -> None:
        proc, out = self.build("defaults", "--theme", "旧书店")
        self.assert_ok(proc)
        plan = self.load(out)
        self.assertEqual(plan["meta"]["use"], "手账")
        self.assertEqual(plan["meta"]["layout_key"], "strip")
        self.assertTrue(any("未指定用途" in w for w in plan["warnings"]))

    # ---------- 8 prompt contract ----------

    def test_08_every_prompt_follows_contract(self) -> None:
        proc, out = self.build(
            "prompt", "--theme", "星际休眠舱", "--use", "立牌", "--complexity", "rich", "--seed", "13"
        )
        self.assert_ok(proc)
        plan = self.load(out)
        for sticker in plan["stickers"]:
            positive = sticker["prompt"]["positive"]
            negative = sticker["prompt"]["negative"]
            for required in REQUIRED_POSITIVE:
                self.assertIn(required, positive, f"{sticker['id']} 缺少 {required}")
            self.assertNotIn("background scenery", positive)
            self.assertIn("no background scenery", negative)
            self.assertIn("no drop shadow", negative)
            self.assertIn("isolated", positive)

    # ---------- 9 reuse across four uses ----------

    def test_09_same_engine_four_uses_differ(self) -> None:
        layout_keys = set()
        titles = set()
        for index, use in enumerate(("手账", "咕卡", "流麻", "立牌")):
            proc, out = self.build(
                f"reuse-{index}", "--theme", "复古便利店", "--use", use, "--style", "复古", "--seed", "21"
            )
            self.assert_ok(proc)
            plan = self.load(out)
            layout_keys.add(plan["meta"]["layout_key"])
            note = (out / "note.md").read_text(encoding="utf-8")
            titles.add(note.splitlines()[0])
            # 同主题同风格，配色不应漂移
            self.assertEqual(plan["meta"]["palette_key"], "retro_pop")
        self.assertEqual(layout_keys, {"strip", "window", "suspended", "frame"})
        self.assertEqual(len(titles), 4)

    # ---------- 10 reproducible with the same seed ----------

    def test_10_same_seed_same_plan(self) -> None:
        args = ("--theme", "海底废弃实验室", "--use", "流麻", "--complexity", "standard", "--seed", "77")
        proc_a, out_a = self.build("repro-a", *args)
        proc_b, out_b = self.build("repro-b", *args)
        self.assert_ok(proc_a)
        self.assert_ok(proc_b)

        plan_a = self.load(out_a)
        plan_b = self.load(out_b)
        plan_a["meta"].pop("generated_at", None)
        plan_b["meta"].pop("generated_at", None)
        self.assertEqual(
            json.dumps(plan_a, ensure_ascii=False, sort_keys=True),
            json.dumps(plan_b, ensure_ascii=False, sort_keys=True),
        )


    def test_11_prompt_only_four_blocks_and_api_boundary(self) -> None:
        proc, out = self.build("workflow", "--theme", "法式厨房", "--use", "立牌", "--seed", "5")
        self.assert_ok(proc)
        plan = self.load(out)
        self.assertEqual(plan["delivery"]["artifact_type"], "prompt_plan")
        self.assertFalse(plan["delivery"]["images_generated"])
        self.assertFalse(plan["delivery"]["api_requests_sent"])
        text = (out / "plan.md").read_text(encoding="utf-8")
        headings = [line for line in text.splitlines() if line.startswith("## ")]
        self.assertEqual(len(headings), 4)
        for title in ("风格锚定参考图提示词", "空基底贴纸提示词", "拆分元素清单", "拼贴操作指南"):
            self.assertIn(title, text)
        self.assertIn("白底", text)
        self.assertIn("不交付这些 PNG", text)
        self.assertFalse(list(out.glob("*.png")))

    def test_12_reference_dependencies_and_count_are_explicit(self) -> None:
        proc, out = self.build("jobs", "--theme", "复古两层小洋房", "--use", "手账", "--complexity", "minimal")
        self.assert_ok(proc)
        plan = self.load(out)
        jobs = plan["generation_jobs"]
        self.assertEqual(len(jobs), len(plan["stickers"]) + 2)
        self.assertEqual([j["kind"] for j in jobs[:2]], ["anchor", "base"])
        seen = set()
        for job in jobs:
            self.assertEqual(job["status"], "not_executed")
            self.assertTrue(set(job["depends_on"]).issubset(seen))
            if job["kind"] != "anchor":
                self.assertEqual(job["reference_task_ids"], ["anchor_00"])
            self.assertTrue(job["prompt_en"] and job["prompt_zh"])
            seen.add(job["id"])
        self.assertEqual({j["element_id"] for j in jobs[2:]}, {s["id"] for s in plan["stickers"]})

    def test_13_complete_props_and_stage_specific_negatives(self) -> None:
        proc, out = self.build("complete-props", "--theme", "法式厨房", "--use", "立牌")
        self.assert_ok(proc)
        plan = self.load(out)
        anchor, base = plan["generation_jobs"][:2]
        self.assertNotIn("no background scenery", anchor["negative_prompt"])
        self.assertIn("Remove all furniture", base["prompt_en"])
        self.assertIn("provided anchor image", base["prompt_en"])
        self.assertIn("vertical 2:3", base["prompt_en"])
        for job in plan["generation_jobs"][2:]:
            for term in ("Only include:", "complete object", "continuous surfaces", "do not cut holes", "unrequested floor tiles"):
                self.assertIn(term, job["prompt_en"])
            self.assertIn("不为其他贴纸扣洞", job["prompt_zh"])
        note = (out / "note.md").read_text(encoding="utf-8")
        self.assertNotIn("直接印", note)
        self.assertNotIn("出图直接抠边就能贴", note)

    def test_14_audit_rejects_missing_reference_dependency(self) -> None:
        proc, out = self.build("bad-reference", "--theme", "旧街区")
        self.assert_ok(proc)
        sys.path.insert(0, str(ROOT / "scripts"))
        from audit import audit
        plan = self.load(out)
        plan["generation_jobs"][2]["reference_task_ids"] = []
        passed, issues, _ = audit(plan)
        self.assertFalse(passed)
        self.assertTrue(any("R11" in issue and "锚定图" in issue for issue in issues))


if __name__ == "__main__":
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(AcceptanceTest)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    total = result.testsRun
    failed = len(result.failures) + len(result.errors)
    print(f"=== {total - failed} passed, {failed} failed ===")
    raise SystemExit(0 if failed == 0 else 1)