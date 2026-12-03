**简体中文** | [English](./i18n/README_en.md)

# Seed Audio 1.5 Prompt Cookbook

**面向创作者与开发者的 Seed Audio 1.5 提示词指南：涵盖「人声 · 音乐 · 音效 · 环境音」四大声音要素书写规范、468 组中英声学关键词、26 套即拷配方包与可安装 Agent Skill。**

[![声学词条](https://img.shields.io/badge/声学词条-468组-14533c?style=flat-square)](./docs/keywords/README.md)
[![即拷配方](https://img.shields.io/badge/组合配方-26套-0f52ba?style=flat-square)](./docs/keywords/README.md)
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

- **[01 · 人声词库（250 组）](./docs/keywords/01-voice-keywords.md)**：括号内挑 **3~5 词**（如 `青年女性，嗓音温润柔和，轻微气泡音，富有磁性，知性松弛`），括号外挑 **1~3 词**。含 16 种中文方言、12 种外语口音与 **30 种视频翻配语种代码全表**。
- **[02 · 音乐词库（60 组）](./docs/keywords/02-music-keywords.md)**：每次挑 **1 曲风 + 2 配器奏法 + 1 避让指令**（如 `悬疑压抑的影视配乐，低音大提琴绵长拉奏搭配空灵合成器低频长音，约 64 BPM，4/4拍，D小调，音量压低铺在对白下方不抢人声。`）。涵盖弦乐拨奏、大提琴、合成器 Pad/Pluck、古筝、琵琶、马林巴、钢片琴等 50 种常用乐器。
- **[03 · 音效与分轨词库（93 组）](./docs/keywords/03-sfx-keywords.md)**：涵盖 12 类时间连接词、12 种“鞋底×地面”脚步矩阵、器物饮品、冷热兵器与多音轨分离正向提取词。
- **[04 · 环境音与通道词库（65 组）](./docs/keywords/04-ambience-keywords.md)**：涵盖 20 类建筑混响、26 类气候城市底声，以及 `透过电话听筒窄带微失真`、`隔着厚重房门画外闷响`、`水下憋闷低通` 等 19 类通道滤波词。

---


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
