#!/usr/bin/env python3
"""Static prompt linter for Seed Audio 1.5 prompts.

Checks common formatting and timing pitfalls before generation:
  - Missing double-quoted speech/lyrics in T2A/TV2A/TAV2A
  - Mandarin > 5.2 chars/s or English > 2.8 words/s speech-rate overflow
  - Transient emotions/filters stuffed inside speaker parentheses & visual-only camera words
"""
from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys
import yaml

ROOT = Path(__file__).resolve().parent.parent
VISUAL_NOISE = ("8k", "4k", "景深", "特写", "推镜头", "拉镜头", "环绕镜头", "冷色调", "暖色调", "16:9")


def lint_text(text: str, mode: str = "T2A", duration: float = 0.0) -> list[tuple[str, str]]:
    issues: list[tuple[str, str]] = []
    if len(text) > 10000:
        issues.append(("ERROR", f"Prompt length ({len(text)} chars) exceeds 10,000-character limit."))

    quotes = [
        (m.group(1) or m.group(2) or "").strip()
        for m in re.finditer(r"“([^”]+)”|\"([^\"]+)\"", text)
    ]
    quotes = [q for q in quotes if q]

    if mode.upper() != "STEM" and not quotes:
        issues.append(("ERROR", "No double-quoted dialogue/lyrics found; wrap spoken or sung lines in double quotes."))

    if mode.upper() == "STEM" and re.search(r"左边|右边|穿.*衣|画面中", text):
        issues.append(("WARN", "Stem separation uses visual/spatial camera descriptions; describe audible timbre or instruments instead."))

    for m in re.finditer(r"[（(]([^（）()\n]+)[）)]", text):
        p = m.group(1)
        if re.search(r"男|女|音|声", p):
            if len(p) > 42 and "@音频" not in p and "reference clip" not in p:
                issues.append(("WARN", f"Speaker profile ({len(p)} chars) exceeds recommended 15-30 char range."))
            if re.search(r"愤怒|咆哮|哭腔|委屈|语速快|语速急|电话|无线电|隔门|混响", p):
                issues.append(("WARN", "Transient emotion/channel filter found inside speaker parentheses; move outside parentheses."))

    if re.search(r"声音好听|好听的背景音乐", text):
        issues.append(("WARN", "Contains vague filler ('声音好听' / '好听的背景音乐'); replace with concrete timbre or instrument descriptors."))

    low = text.lower()
    hit_vis = [w for w in VISUAL_NOISE if w in low]
    if hit_vis:
        issues.append(("WARN", f"Contains visual-only camera terms ({', '.join(hit_vis)}); keep only acoustic materials."))

    if duration > 0 and quotes and mode.upper() != "STEM":
        zh_chars = len(re.sub(r"[^\u4e00-\u9fff]", "", "".join(quotes)))
        en_words = len([w for w in " ".join(quotes).split() if re.search(r"[A-Za-z]", w)])
        if zh_chars > 0 and (zh_chars / duration) > 5.2:
            issues.append(("ERROR", f"Mandarin rate {zh_chars / duration:.1f} chars/s exceeds 5.2 chars/s safe ceiling."))
        if en_words > 3 and (en_words / duration) > 2.8:
            issues.append(("ERROR", f"English rate {en_words / duration:.1f} words/s exceeds 2.8 words/s safe ceiling."))

    return issues


def run_self_test() -> int:
    tpl_files = sorted((ROOT / "data" / "templates").glob("*.yaml"))
    for p in tpl_files:
        tpl = yaml.safe_load(p.read_text(encoding="utf-8"))
        mode = tpl["mode"]
        m_dur = re.search(r"(\d+)", str(tpl.get("duration_hint", "")))
        dur = float(m_dur.group(1)) if m_dur and "-" not in str(tpl.get("duration_hint", "")) else 0.0
        for lang_key in ("prompt_zh", "prompt_en"):
            probs = lint_text(tpl[lang_key], mode=mode, duration=dur)
            if probs:
                print(f"[FAIL] {p.name} ({lang_key}): {probs}", file=sys.stderr)
                return 1
    valid_t2a = (
        "安静室内，声场干净贴耳。林夏（青年女性，嗓音温润柔和，轻微气声）"
        "放缓语速，轻声说道：“早一点，也慢一点。”"
    )
    valid_stem = "分离为三条等长音轨：男主对白轨、女主对白轨、动作音效轨。"
    assert not [x for x in lint_text(valid_t2a, mode="T2A", duration=10) if x[0] == "ERROR"]
    assert not [x for x in lint_text(valid_stem, mode="STEM") if x[0] == "ERROR"]
    # Verify negative cases are caught
    assert any(lvl == "ERROR" for lvl, _ in lint_text("纯雨夜环境音，无任何说话声。", mode="T2A"))
    assert any(lvl == "WARN" for lvl, _ in lint_text("提取画面左边穿蓝衣女人的声音", mode="STEM"))
    assert any(lvl == "ERROR" for lvl, _ in lint_text("林夏说道：“一二三四五六七八九十十一十二十三”", mode="T2A", duration=2.0))
    print(f"LINT_SELF_TEST_OK ({len(tpl_files)} templates checked + guard assertions passed)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("file", nargs="?", help="Path to prompt text file")
    ap.add_argument("--mode", default="T2A", choices=["T2A", "TA2A", "TV2A", "TAV2A", "STEM"])
    ap.add_argument("--duration", type=float, default=0.0)
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()

    if args.self_test:
        return run_self_test()
    if not args.file:
        ap.error("Provide a prompt file path or --self-test")

    content = Path(args.file).read_text(encoding="utf-8")
    findings = lint_text(content, mode=args.mode, duration=args.duration)
    if not findings:
        print("OK: No issues detected.")
        return 0
    for lvl, msg in findings:
        print(f"[{lvl}] {msg}")
    return 1 if any(lvl == "ERROR" for lvl, _ in findings) else 0


if __name__ == "__main__":
    raise SystemExit(main())
