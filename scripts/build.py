#!/usr/bin/env python3
"""Single-source Markdown & Skill compiler for Seed Audio 1.5 Prompt Cookbook.

Reads `data/{lexicon,templates,rules.yaml,presets.yaml}` and generates:
  - README.md & i18n/README_en.md
  - docs/rules/{README,01-voice-rules,02-music-rules,03-sfx-rules,04-ambience-rules}.md
  - docs/keywords/{README,01-voice-keywords,02-music-keywords,03-sfx-keywords,04-ambience-keywords}.md
  - docs/templates/README.md (and per-template pages when templates exist)
  - docs/pitfalls.md
  - skills/seed-audio-1-5/{SKILL.md,references/*.md}
"""
from __future__ import annotations

import argparse
from pathlib import Path
import sys
import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

PILLAR_META = [
    ("voice", "01", "人声（Voice & Speech）", ["speaker_profile", "accents_and_languages", "vocal_delivery"]),
    ("music", "02", "音乐（Music & Score）", ["music_score"]),
    ("sfx", "03", "音效（SFX & Foley）", ["foley_sfx", "stem_directives"]),
    ("ambience", "04", "环境音（Ambience & Space）", ["space_ambience"]),
]

TIER_BADGE = {
    "core": "`🔥 高频核心`",
    "common": "`✨ 常用推荐`",
    "specialized": "`🎯 场景特化`",
}


def load_all():
    cats = [yaml.safe_load(p.read_text(encoding="utf-8")) for p in sorted((DATA / "lexicon").glob("*.yaml"))]
    cat_by_id = {c["id"]: c for c in cats}
    rules = yaml.safe_load((DATA / "rules.yaml").read_text(encoding="utf-8"))
    presets = yaml.safe_load((DATA / "presets.yaml").read_text(encoding="utf-8"))
    templates = [yaml.safe_load(p.read_text(encoding="utf-8")) for p in sorted((DATA / "templates").glob("*.yaml"))]
    return cats, cat_by_id, rules, presets, templates


def gen_keyword_page(pid: str, num: str, title: str, cat_ids: list[str], cat_by_id: dict, presets: dict) -> str:
    ug = presets["usage_guides"][pid]
    packs = presets["preset_packs"][pid]
    sub_cats = [cat_by_id[cid] for cid in cat_ids]
    n_kw = sum(len(g["keywords"]) for c in sub_cats for g in c["groups"])

    lines = [
        "[← 返回关键词总览](./README.md) · [返回仓库首页](../../README.md)",
        "",
        f"# {num} · {title} 关键词库（共 {n_kw} 组）",
        "",
        "<!-- 由 data/ 自动生成，请勿手改；修改 data/lexicon/*.yaml 或 data/presets.yaml 后运行 python3 scripts/build.py -->",
        "",
        "## 1. 怎么放、选几个、先后顺序",
        "",
        f"- **放哪儿**：{ug['where']}",
        f"- **选几个**：{ug['how_many']}",
        f"- **排列顺序**：{ug['priority']}",
        "",
        "## 2. 即拷即用组合配方包（Preset Combos）",
        "",
        "| 配方名称 | 适用场景 | 中文直接复制配方 | English Equivalent |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for pk in packs:
        lines.append(f"| **{pk['name']}** | {pk['scene']} | `{pk['snippet_zh']}` | `{pk['snippet_en']}` |")
    lines.append("")

    lines.append("## 3. 分层原子关键词表")
    lines.append("")
    lines.append("> 推荐度标识：`🔥 高频核心` 表示实测听感最鲜明、最稳妥的基础词；`✨ 常用推荐` 表示通用进阶修饰词；`🎯 场景特化` 表示特定题材/语种/后期词。")
    lines.append("")

    for c in sub_cats:
        lines.extend([
            f"### {c['title_zh']}（{c['title_en']}）",
            "",
            f"> **写作要点**：{c['writing_tip']}",
            "",
        ])
        for g in c["groups"]:
            badge = TIER_BADGE.get(g["tier"], g["tier"])
            lines.append(f"#### {g['name_zh']} {badge}")
            if g.get("note"):
                lines.append(f"*{g['note']}*")
            lines.extend([
                "",
                "| 中文推荐标签（点击复制） | English Tag | 听感作用与适用场景 |",
                "| :--- | :--- | :--- |",
            ])
            for kw in g["keywords"]:
                zh = kw["zh"].replace("|", "\\|")
                en = kw["en"].replace("|", "\\|")
                usg = (kw.get("usage") or "—").replace("|", "\\|")
                lines.append(f"| `{zh}` | `{en}` | {usg} |")
            lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def gen_keywords_index(cat_by_id: dict, presets: dict) -> str:
    lines = [
        "[← 返回仓库首页](../../README.md)",
        "",
        "# 🎛️ Seed Audio 1.5 四大要素声学关键词总览",
        "",
        "本词库按 **人声、音乐、音效、环境音** 四大声音要素分册整理，每册均遵循 **「位置与选词数量法则 → 即拷组合配方包 → 分层原子词表」** 的三段式结构，方便按需检索复制。",
        "",
        "## 分册入口",
        "",
        "| 要素分册 | 收录范围 | 每次推荐选词量 | 组合配方数 |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for pid, num, title, cids in PILLAR_META:
        cnt = sum(len(g["keywords"]) for cid in cids for g in cat_by_id[cid]["groups"])
        ug = presets["usage_guides"][pid]
        n_pk = len(presets["preset_packs"][pid])
        lines.append(f"| [**{num} · {title}**](./{num}-{pid}-keywords.md) | **{cnt} 组**中英词条 | {ug['how_many'].split('。')[0]} | {n_pk} 套即拷配方 |")
    lines.extend([
        "",
        "## 常用组合配方速取（Top 12）",
        "",
        "| 要素 | 配方名 | 直接复制文本 |",
        "| :--- | :--- | :--- |",
    ])
    for pid, _, title, _ in PILLAR_META:
        short_t = title.split("（")[0]
        for pk in presets["preset_packs"][pid][:3]:
            lines.append(f"| **{short_t}** | {pk['name']} | `{pk['snippet_zh']}` |")
    return "\n".join(lines).rstrip() + "\n"


def gen_rules_pages(rules: dict) -> dict[str, str]:
    out: dict[str, str] = {}
    idx_lines = [
        "[← 返回仓库首页](../../README.md)",
        "",
        f"# 📐 {rules['title_zh']}",
        "",
        f"> {rules['summary']}",
        "",
        "## 四大要素规范导航与核心句式",
        "",
        "| 声音要素 | 标准句式骨架 | 关键篇幅建议 | 详细规范页 |",
        "| :--- | :--- | :--- | :--- |",
    ]
    num_map = {"voice": "01", "music": "02", "sfx": "03", "ambience": "04"}
    for p in rules["pillars"]:
        n = num_map[p["id"]]
        b0 = p["budgets"][0]["target"].split("（")[0]
        idx_lines.append(f"| **{p['name_zh'].split('（')[0]}** | `{p['formula']}` | {b0} | [查看细则 →](./{n}-{p['id']}-rules.md) |")

        p_lines = [
            "[← 返回四大要素规范总表](./README.md) · [返回仓库首页](../../README.md)",
            "",
            f"# {n} · {p['name_zh']}",
            "",
            "## 标准句式公式",
            "",
            "```text",
            p["formula"],
            "```",
            "",
            "## 经验字数与时长容量标准",
            "",
            "| 细分模块 | 适用位置与使用时机 | 推荐篇幅 / 容量区间 | 注意事项与硬性边界 |",
            "| :--- | :--- | :--- | :--- |",
        ]
        for b in p["budgets"]:
            p_lines.append(f"| **{b['slot']}** | {b['scope']} | **{b['target']}** | {b['limit']} |")
        p_lines.extend(["", "## 书写与格式规范（正反例对照）", ""])
        for i, r in enumerate(p["rules"], 1):
            p_lines.extend([
                f"### 规则 {i}：{r['title']}",
                "",
                r["detail"],
                "",
                f"- ✅ **推荐写法**：`{r['good']}`",
                f"- ❌ **错误写法**：`{r['bad']}`",
                "",
            ])
        out[f"docs/rules/{n}-{p['id']}-rules.md"] = "\n".join(p_lines).rstrip() + "\n"

    idx_lines.extend([
        "",
        "## 全局总字数、时间码与参考素材规格",
        "",
        "| 项目 | 规格标准 | 实操说明 |",
        "| :--- | :--- | :--- |",
    ])
    for m in rules["global_specs"]:
        idx_lines.append(f"| **{m['item']}** | `{m['spec']}` | {m['note']} |")
    out["docs/rules/README.md"] = "\n".join(idx_lines).rstrip() + "\n"
    return out


def gen_template_pages(templates: list[dict]) -> dict[str, str]:
    out: dict[str, str] = {}
    if not templates:
        out["docs/templates/README.md"] = "\n".join([
            "[← 返回仓库首页](../../README.md)",
            "",
            "# 🧩 场景提示词模板（待更新）",
            "",
            "> 预留目录：后续在 `data/templates/` 下按 [`schema/template.schema.json`](../../schema/template.schema.json) 新增 `*.yaml` 并运行 `python3 scripts/build.py` 即可生成对应场景模板文档。",
            "",
        ])
        return out
    idx = [
        "[← 返回仓库首页](../../README.md)",
        "",
        "# 🧩 场景提示词模板库",
        "",
        "| 编号 | 分类 | 模板名称 | 模态与时长 | 入口 |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for i, t in enumerate(templates, 1):
        fn = f"{t['slug']}.md"
        idx.append(f"| {i:02d} | {t['category']} | **{t['title_zh']}** | `{t['mode']} · {t['duration_hint']}` | [打开模板 →](./{fn}) |")
        pf = t["pillars_focus"]
        page = [
            "[← 返回全部场景模板](./README.md) · [返回仓库首页](../../README.md)",
            "",
            f"# {t['title_zh']}",
            "",
            f"> **分类**：{t['category']} · **适用模态**：`{t['mode']}` · **建议时长**：`{t['duration_hint']}`",
            "",
            "## 1. 填空骨架",
            "",
            "```text",
            t["skeleton_zh"].strip(),
            "```",
            "",
            "## 2. 四大声音要素拆解",
            "",
            f"- **人声（Voice）**：{pf['voice']}",
            f"- **音乐（Music）**：{pf['music']}",
            f"- **音效（SFX）**：{pf['sfx']}",
            f"- **环境音（Ambience）**：{pf['ambience']}",
            "",
            "## 3. 中文成品示例",
            "",
            "```text",
            t["prompt_zh"].strip(),
            "```",
            "",
            "## 4. English Example",
            "",
            "```text",
            t["prompt_en"].strip(),
            "```",
        ]
        out[f"docs/templates/{fn}"] = "\n".join(page).rstrip() + "\n"
    out["docs/templates/README.md"] = "\n".join(idx).rstrip() + "\n"
    return out


def gen_pitfalls(anti_cat: dict) -> str:
    lines = [
        "[← 返回仓库首页](../README.md)",
        "",
        "# 🛠️ 提示词自检与常见写作误区（Prompt Checklist & Pitfalls）",
        "",
        f"> {anti_cat['writing_tip']}",
        "",
    ]
    for g in anti_cat["groups"]:
        lines.extend([
            f"## {g['name_zh']}（{g['name_en']}）",
            "",
            "| 常见误区与推荐改写 | English Summary | 作用说明 |",
            "| :--- | :--- | :--- |",
        ])
        for kw in g["keywords"]:
            lines.append(f"| {kw['zh']} | {kw['en']} | `{kw.get('usage', '')}` |")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def gen_skills(rules: dict, presets: dict) -> dict[str, str]:
    skill_main = """---
name: seed-audio-1-5
description: Write production-ready Seed Audio 1.5 prompts across Text-to-Audio (T2A), Video Dubbing/Scoring (TV2A/TAV2A), 6-minute audio dramas, and Multi-Stem Separation using four-pillar acoustic rules.
---

# Seed Audio 1.5 Director Skill

Turn a user's creative idea, silent video description, or script into a production-ready **Seed Audio 1.5** prompt.

## Operating Workflow

1. **Choose Mode**: `T2A` (text/image to scene), `TV2A` (silent/re-scored video), `TAV2A` (video + `@音频1`..`@音频6` voice references), or `STEM` (up to 6 equal-length tracks).
2. **Apply the Four-Pillar Skeleton**:
   - **Ambience (环境音, 20–50 chars)**: State physical space, reverb dryness/decay, and continuous bed once before the first line (`极低电平录音室底噪` for clean voiceovers). Add `只朗读引号里的台词，不朗读角色名、时间码与屏幕字幕`.
   - **Music (音乐, 45–85 chars)**: Genre/mood + 1–3 specific instruments & articulations + approximate integer BPM/meter/key + **explicit mix hierarchy** (`音量压低铺在对白下方不抢人声` during speech; `作为前景音乐饱满推起` during silent action; or `全程无背景音乐`).
   - **Voice (人声, profile 15–30 chars + delivery 4–20 chars)**: Define stable traits once in `角色名（年龄性别，音区厚薄，音色质感，气质，口音/@音频X）` on first turn; place transient emotion, breaths, and channel filters (`透过电话听筒传来`) outside parentheses before `动词：“台词。”`.
   - **SFX (音效, 12–35 chars per hit)**: Bind physical material actions to speech boundaries with relational connectors (`说话期间伴随着……`, `句首伴随着……`, `句尾紧接着……`, `接触时给钝实声，离开时立即收住`).
3. **Run Checklist Before Output**:
   - Wrap all spoken or sung lines in double quotes (`“...”`) in `T2A`/`TV2A`/`TAV2A`.
   - Speech rate stays within **3.0–4.8 Mandarin chars/sec** or **2.0–2.5 English words/sec**; 2–6 min scripts leave **8–12s pure soundscape breathing room per minute**.
   - Zero camera-only visual noise (`8K`, `景深`, `推拉镜头`) and concrete acoustic traits instead of vague filler (`"声音好听"`).
   - Describe `STEM` separation targets with positive audible features (timbre, gender, instruments, transient Foley vs continuous ambience), never visual clothing.

## Progressive References

- Detailed budgets & positive/negative examples: `references/four-pillars-rules.md`
- Ready-to-use persona, music, SFX, and space combos: `references/preset-recipes.md`
"""
    ref_rules = ["# Four-Pillar Rules & Character Budgets\n"]
    for p in rules["pillars"]:
        ref_rules.append(f"## {p['name_zh']}\n- Formula: `{p['formula']}`")
        for b in p["budgets"]:
            ref_rules.append(f"- **{b['slot']}**: {b['target']} ({b['limit']})")
        ref_rules.append("")

    ref_presets = ["# Ready-to-Copy Acoustic Preset Combos\n"]
    for pid, _, title, _ in PILLAR_META:
        ref_presets.append(f"## {title}")
        for pk in presets["preset_packs"][pid]:
            ref_presets.append(f"- **{pk['name']}** ({pk['scene']}): `{pk['snippet_zh']}`")
        ref_presets.append("")

    return {
        "skills/seed-audio-1-5/SKILL.md": skill_main.strip() + "\n",
        "skills/seed-audio-1-5/references/four-pillars-rules.md": "\n".join(ref_rules).rstrip() + "\n",
        "skills/seed-audio-1-5/references/preset-recipes.md": "\n".join(ref_presets).rstrip() + "\n",
    }


def gen_root_readmes(total_kw: int, n_presets: int, templates: list[dict], presets: dict) -> tuple[str, str]:
    tpl_block = (
        "\n## 🧩 场景提示词模板\n\n"
        "| 模态 | 场景分类 | 模板名称 | 建议时长 |\n| :--- | :--- | :--- | :--- |\n"
        + "\n".join(
            f"| `{t['mode']}` | {t['category']} | [**{t['title_zh']}**](./docs/templates/{t['slug']}.md) | `{t['duration_hint']}` |"
            for t in templates
        )
        + "\n\n---"
        if templates
        else ""
    )
    zh = f"""**简体中文** | [English](./i18n/README_en.md)

# Seed Audio 1.5 Prompt Cookbook

**面向创作者与开发者的 Seed Audio 1.5 提示词指南：涵盖「人声 · 音乐 · 音效 · 环境音」四大声音要素书写规范、{total_kw} 组中英声学关键词、{n_presets} 套即拷配方包与可安装 Agent Skill。**

[![声学词条](https://img.shields.io/badge/声学词条-{total_kw}组-14533c?style=flat-square)](./docs/keywords/README.md)
[![即拷配方](https://img.shields.io/badge/组合配方-{n_presets}套-0f52ba?style=flat-square)](./docs/keywords/README.md)
[![Agent Skill](https://img.shields.io/badge/Agent_Skill-Codex_%7C_Claude_Code-b45309?style=flat-square)](./skills/seed-audio-1-5/SKILL.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-lightgrey?style=flat-square)](./LICENSE)

---

## 目录

- [🚀 快速开始](#-快速开始)
- [🧭 任务直达导航](#-任务直达导航)
- [📐 四大声音要素黄金法则（人声 · 音乐 · 音效 · 环境音）](#-四大声音要素黄金法则人声--音乐--音效--环境音)
- [🎛️ 关键词怎么选？即拷配方与分层词库](#️-关键词怎么选即拷配方与分层词库)
- [🧰 安装 AI Agent Skill（Codex / Claude Code / Cursor）](#-安装-ai-agent-skillcodex--claude-code--cursor)
- [🛠️ 提示词自检与常见误区](#️-提示词自检与常见误区)
- [🤝 仓库维护说明](#-仓库维护说明)
- [💬 交流群与联系作者](#-交流群与联系作者)

---

## 🚀 快速开始

| 使用方式 | 适用人群 | 操作步骤 |
| :--- | :--- | :--- |
| **方式 A：查四要素规范 + 复制声学配方** | 视频创作者、编导、声音设计 | 先看下方各要素句式与建议字数，再从 [即拷声学配方与关键词总览](./docs/keywords/README.md) 挑出音色、配乐、拟音与环境词组合成段。 |
| **方式 B：安装 Agent `SKILL.md`** | Claude Code、Codex、Cursor 用户 | 安装 [`skills/seed-audio-1-5`](./skills/seed-audio-1-5/SKILL.md)，直接将剧情或静音视频画面描述交给 Agent 自动生成合规提示词。 |

## 🧭 任务直达导航

| 我想解决的问题 | 推荐直达入口 |
| :--- | :--- |
| 第一次写提示词，想知道**每部分写多少字、标点怎么打** | [四大要素书写规范与建议字数总表](./docs/rules/README.md) |
| 告别电子播音腔，挑**有颗粒感的真人声线、方言口音或 30 语种代码** | [01 · 人声关键词库与角色预设包](./docs/keywords/01-voice-keywords.md) |
| 让背景配乐**不盖住台词**，或者查 **50 种中西乐器准确奏法词** | [02 · 音乐关键词库与配器配方包](./docs/keywords/02-music-keywords.md) |
| 给无声视频卡准**脚步、器物接触、武打兵器与留白收束** | [03 · 音效关键词库与连接词公式](./docs/keywords/03-sfx-keywords.md) |
| 塑造**录音棚极低底噪、雨夜书房、地下车库混响或隔门/电话滤波** | [04 · 环境音关键词库与声场预设包](./docs/keywords/04-ambience-keywords.md) |
| 提交生成前核对**引号、语速、参数互斥与视觉废词** | [提示词自检与常见写作误区](./docs/pitfalls.md) |

---

## 📐 四大声音要素黄金法则（人声 · 音乐 · 音效 · 环境音）

Seed Audio 1.5 的输入是一份**四声部协同的时间轴导演脚本**。四大声音要素的推荐句式、篇幅区间与核心规范如下（完整正反例见 [`docs/rules/`](./docs/rules/README.md)）：

| 要素 | 标准句式骨架 | 推荐篇幅 / 容量区间 | 最关键的一条书写规范 |
| :--- | :--- | :--- | :--- |
| **[人声](./docs/rules/01-voice-rules.md)** | `角色（年龄性别，音区，质感，气质，@音频X）语气语速 + 动词：“台词。”` | 首次括号 **15~30字**（后续复用角色名）；语速 **3.0~4.8字/秒** | 双引号专用于发声台词；稳定音色放括号内，单句愤怒/电话滤波移至括号外 |
| **[音乐](./docs/rules/02-music-rules.md)** | `曲风情绪 + 主奏/伴奏乐器奏法 + BPM/拍号/调式 + 主次避让` | 进入描述 **45~85字**；停止/淡出短句 **5~15字** | 对白期间必写 **`音量压低铺在对白下方不抢人声`**；无台词动作段写 **`作为前景音乐饱满推起`** |
| **[音效](./docs/rules/03-sfx-rules.md)** | `时序/交叠连接词 + 接触双方物理材质与机制 + 质地与收束` | 单条瞬态拟音 **12~35字**；短时间窗聚焦 1~2 个动作 | 忌孤立罗列“传来一声……”，用 **`说话期间伴随 / 句尾紧接着 / 离开时立即收住`** 锚定时间线 |
| **[环境音](./docs/rules/04-ambience-rules.md)** | `具体物理空间 + 混响干湿贴耳度 + 持续底声 + 持续范围` | 开场空间 **20~50字**；长音频每分钟留 **8~12s 呼吸窗** | 同一空间全篇只写一次；纯净口播显式写 **`极低电平录音室底噪，声场干净通透`** |

---

## 🎛️ 关键词怎么选？即拷配方与分层词库

避免在一句话里堆砌过多近义形容词。遵循各分册顶部的 **「选词数量建议 + 优先级顺序」**，或直接复制高频预制配方：

- **[01 · 人声词库（250 组）](./docs/keywords/01-voice-keywords.md)**：括号内挑 **3~5 词**（如 `{presets['preset_packs']['voice'][0]['snippet_zh']}`），括号外挑 **1~3 词**。含 16 种中文方言、12 种外语口音与 **30 种视频翻配语种代码全表**。
- **[02 · 音乐词库（60 组）](./docs/keywords/02-music-keywords.md)**：每次挑 **1 曲风 + 2 配器奏法 + 1 避让指令**（如 `{presets['preset_packs']['music'][0]['snippet_zh']}`）。涵盖弦乐拨奏、大提琴、合成器 Pad/Pluck、古筝、琵琶、马林巴、钢片琴等 50 种常用乐器。
- **[03 · 音效与分轨词库（93 组）](./docs/keywords/03-sfx-keywords.md)**：涵盖 12 类时间连接词、12 种“鞋底×地面”脚步矩阵、器物饮品、冷热兵器与多音轨分离正向提取词。
- **[04 · 环境音与通道词库（65 组）](./docs/keywords/04-ambience-keywords.md)**：涵盖 20 类建筑混响、26 类气候城市底声，以及 `透过电话听筒窄带微失真`、`隔着厚重房门画外闷响`、`水下憋闷低通` 等 19 类通道滤波词。

---
{tpl_block}

## 🧰 安装 AI Agent Skill（Codex / Claude Code / Cursor）

```bash
# 克隆本仓库后复制到本地 Agent 目录
mkdir -p ~/.claude/skills/seed-audio-1-5 ~/.codex/skills/seed-audio-1-5
cp -r skills/seed-audio-1-5/* ~/.claude/skills/seed-audio-1-5/
cp -r skills/seed-audio-1-5/* ~/.codex/skills/seed-audio-1-5/
```

---

## 🛠️ 提示词自检与常见误区

提交生成前，可对照 [常见写作误区清单](./docs/pitfalls.md) 或使用仓库内置的轻量脚本自检台词引号、语速上限、角色括号边界与视觉废词：

```bash
python3 scripts/lint_prompt.py your_prompt.txt --mode TV2A --duration 20
```

---

## 🤝 仓库维护说明

本仓库采用 **`data/` 单一事实源 + 脚本自动编译** 结构：

- **改词条 / 加配方 / 后续补充模板**：直接编辑 `data/lexicon/*.yaml`、`data/presets.yaml`、`data/rules.yaml` 或 `data/templates/*.yaml`。
- **一键重编文档与 Skill**：运行 `python3 scripts/build.py`（自动同步生成 `README.md`、`i18n/README_en.md`、`docs/` 与 `skills/`）。
- **一致性与格式检查**：运行 `python3 scripts/validate_repo.py` 与 `python3 scripts/lint_prompt.py --self-test`。

---

## 💬 交流群与联系作者

欢迎加入 **Seed Audio 非官方交流群**，交流使用体验、提示词写法与改进建议，也可以添加作者微信。

| Seed Audio 交流群 2（非官方） | 作者微信 |
| :---: | :---: |
| <img src="./assets/wechat-group-qr.jpg" alt="Seed Audio 非官方交流群二维码" width="280"> | <img src="./assets/wechat-qr.jpg" alt="作者微信二维码" width="280"> |
| [查看群二维码原图](./assets/wechat-group-qr.jpg) | [查看作者二维码原图](./assets/wechat-qr.jpg) |

群二维码有效期：**2026 年 12 月 10 日前**。若二维码失效，可添加作者微信咨询入群。
"""

    en = f"""[简体中文](../README.md) | **English**

# Seed Audio 1.5 Prompt Cookbook

**Practical prompt engineering guide, four-pillar formatting & length rules, {total_kw}-entry bilingual acoustic keyword lexicon, {n_presets} ready-to-copy preset combos, and installable Agent `SKILL.md` for Seed Audio 1.5.**

## Quick Links

- **Four-Pillar Rules & Length Guidelines**: [`docs/rules/README.md`](../docs/rules/README.md) (`Voice` · `Music` · `SFX` · `Ambience`)
- **Four-Pillar Keyword Lexicon & Preset Combos ({total_kw} entries)**: [`docs/keywords/README.md`](../docs/keywords/README.md)
- **Prompt Checklist & Common Pitfalls**: [`docs/pitfalls.md`](../docs/pitfalls.md)
- **Installable Agent Skill**: [`skills/seed-audio-1-5/SKILL.md`](../skills/seed-audio-1-5/SKILL.md)

## Install Skill & Run Linter

```bash
# Copy Skill into Claude Code or Codex
mkdir -p ~/.claude/skills/seed-audio-1-5 ~/.codex/skills/seed-audio-1-5
cp -r skills/seed-audio-1-5/* ~/.claude/skills/seed-audio-1-5/
cp -r skills/seed-audio-1-5/* ~/.codex/skills/seed-audio-1-5/

# Lint a prompt before generation
python3 scripts/lint_prompt.py prompt.txt --mode TV2A --duration 20

# Rebuild all Markdown docs and Skill files from data/
python3 scripts/build.py && python3 scripts/validate_repo.py
```

## Community & Contact

Join the **unofficial Seed Audio WeChat community** to discuss usage, prompt writing, and suggestions for this cookbook, or connect with the author directly.

| Seed Audio Group 2 (Unofficial) | Author's WeChat |
| :---: | :---: |
| <img src="../assets/wechat-group-qr.jpg" alt="Unofficial Seed Audio WeChat group QR code" width="280"> | <img src="../assets/wechat-qr.jpg" alt="Author's WeChat QR code" width="280"> |
| [View the full-size group QR code](../assets/wechat-group-qr.jpg) | [View the full-size author QR code](../assets/wechat-qr.jpg) |

The group QR code is valid **before December 10, 2026**. If it expires, contact the author on WeChat to ask about joining.
"""
    return zh.strip() + "\n", en.strip() + "\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    cats, cat_by_id, rules, presets, templates = load_all()
    main_kw = sum(len(g["keywords"]) for c in cats if c["id"] != "antipatterns" for g in c["groups"])
    n_presets = sum(len(v) for v in presets["preset_packs"].values())

    files: dict[str, str] = {}
    zh_readme, en_readme = gen_root_readmes(main_kw, n_presets, templates, presets)
    files["README.md"] = zh_readme
    files["i18n/README_en.md"] = en_readme

    files.update(gen_rules_pages(rules))
    files["docs/keywords/README.md"] = gen_keywords_index(cat_by_id, presets)
    for pid, num, title, cids in PILLAR_META:
        files[f"docs/keywords/{num}-{pid}-keywords.md"] = gen_keyword_page(pid, num, title, cids, cat_by_id, presets)

    files.update(gen_template_pages(templates))
    files["docs/pitfalls.md"] = gen_pitfalls(cat_by_id["antipatterns"])
    files.update(gen_skills(rules, presets))

    if args.check:
        for rel, expected in files.items():
            p = ROOT / rel
            if not p.exists() or p.read_text(encoding="utf-8") != expected:
                print(f"[DRIFT] {rel} is out of sync; run `python3 scripts/build.py`.", file=sys.stderr)
                return 1
        print(f"BUILD_CHECK_OK ({len(files)} generated artifacts in sync)")
        return 0

    for rel, content in files.items():
        p = ROOT / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8")
    print(f"BUILT {len(files)} files (keywords={main_kw}, presets={n_presets}, templates={len(templates)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
