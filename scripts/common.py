"""Common helpers: paths, knowledge loading, input normalization, deterministic seeds."""

from __future__ import annotations

import hashlib
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REFERENCES = ROOT / "references"

# 五层顺序：从最底到最上，不可颠倒
LAYER_ORDER = ["background", "midground", "subject", "foreground", "fragments"]

LAYER_CN = {
    "background": "远景打底",
    "midground": "中景",
    "subject": "主体",
    "foreground": "前景",
    "fragments": "小碎件",
}

LAYER_ABBR = {
    "background": "BG",
    "midground": "MG",
    "subject": "SJ",
    "foreground": "FG",
    "fragments": "FR",
}

Z_ORDER_CN = [
    "第 1 层（最底）",
    "第 2 层",
    "第 3 层",
    "第 4 层",
    "第 5 层（最上）",
]


class SkillError(Exception):
    """带退出码的业务异常，plan.py 会按 code 退出。"""

    def __init__(self, code: int, message: str) -> None:
        super().__init__(message)
        self.code = code
        self.message = message


def load_reference(filename: str) -> dict:
    path = REFERENCES / filename
    if not path.is_file():
        raise SkillError(4, f"知识库文件缺失：{path}")
    try:
        with path.open("r", encoding="utf-8") as fh:
            return json.load(fh)
    except (json.JSONDecodeError, OSError) as exc:
        raise SkillError(4, f"知识库读取失败：{path}（{exc}）") from exc


def stable_seed(text: str) -> int:
    """跨进程稳定的种子（不能用内置 hash，它每个进程都变）。"""
    digest = hashlib.md5(text.encode("utf-8")).hexdigest()
    return int(digest[:8], 16) % 100000


_USE_ALIASES = {
    "手账": "手账",
    "手帐": "手账",
    "手帐本": "手账",
    "journal": "手账",
    "咕卡": "咕卡",
    "卡套": "咕卡",
    "guka": "咕卡",
    "流麻": "流麻",
    "亚克力": "流麻",
    "流沙麻将": "流麻",
    "立牌": "立牌",
    "桌面立牌": "立牌",
    "摆台": "立牌",
    "stand": "立牌",
}


def normalize_use(raw: str | None) -> tuple[str, str | None]:
    """返回 (标准用途, 警告)。非法输入回退手账，并给出可读提示。"""
    text = (raw or "").strip()
    if not text:
        return "手账", "未指定用途，已回退为「手账」"
    found = _USE_ALIASES.get(text) or _USE_ALIASES.get(text.lower())
    if found:
        return found, None
    return "手账", f"用途「{text}」不在支持范围（手账/咕卡/流麻/立牌），已回退为「手账」"


_COMPLEXITY_ALIASES = {
    "minimal": "minimal",
    "简约": "minimal",
    "简约版": "minimal",
    "simple": "minimal",
    "standard": "standard",
    "标准": "standard",
    "标准版": "standard",
    "normal": "standard",
    "rich": "rich",
    "堆满": "rich",
    "堆满版": "rich",
    "复杂": "rich",
}


def normalize_complexity(raw: str | None) -> tuple[str, str | None]:
    text = (raw or "").strip()
    if not text:
        return "standard", None
    found = _COMPLEXITY_ALIASES.get(text) or _COMPLEXITY_ALIASES.get(text.lower())
    if found:
        return found, None
    return "standard", f"复杂度「{text}」无法识别，已回退为「标准版」"


_MATERIALS = {"和纸", "PET", "镭射", "白墨", "亮膜", "混合"}


def normalize_material(raw: str | None) -> tuple[str, str | None]:
    text = (raw or "").strip()
    if not text:
        return "混合", None
    upper = text.upper()
    if upper == "PET":
        return "PET", None
    if text in _MATERIALS:
        return text, None
    return "混合", f"材质「{text}」无法识别，已回退为「混合」（按元素推荐）"


def canon_theme(library: dict, raw: str | None) -> tuple[str, dict, bool]:
    """返回 (key, theme, is_generic)。未收录时走泛化模板，不抛错。"""
    themes = library.get("themes", {})
    text = (raw or "").strip()
    if not text:
        return "generic", library["generic"], True
    lowered = text.lower()
    for key, theme in themes.items():
        candidates = [key, theme.get("name", "")] + list(theme.get("aliases", []))
        for cand in candidates:
            if not cand:
                continue
            if lowered == str(cand).lower():
                return key, theme, False
    # 宽松匹配：输入包含主题名，或主题名包含输入
    for key, theme in themes.items():
        name = str(theme.get("name", ""))
        if name and (name in text or text in name):
            return key, theme, False
    return "generic", library["generic"], True


def ensure_out_dir(path: Path) -> None:
    try:
        path.mkdir(parents=True, exist_ok=True)
        probe = path / ".write_probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
    except OSError as exc:
        raise SkillError(3, f"输出目录不可写：{path}（{exc}）") from exc


def setup_stdout() -> None:
    """Match the console code page on Windows so Chinese does not become mojibake.

    When output is redirected (tests, pipes) there is no device encoding, so we
    leave the stream alone and let the caller decode explicitly.
    """
    if os.name != "nt":
        return
    try:
        console_encoding = os.device_encoding(1)
    except (OSError, ValueError):
        console_encoding = None
    if not console_encoding:
        return
    try:
        "造景贴纸".encode(console_encoding)
    except (UnicodeEncodeError, LookupError):
        return
    for stream_name in ("stdout", "stderr"):
        stream = getattr(sys, stream_name, None)
        if stream is None or not hasattr(stream, "reconfigure"):
            continue
        try:
            stream.reconfigure(encoding=console_encoding, errors="replace")
        except (OSError, ValueError):
            pass