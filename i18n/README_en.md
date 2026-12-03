[简体中文](../README.md) | **English**

# Seed Audio 1.5 Prompt Cookbook

**Practical prompt engineering guide, four-pillar formatting & length rules, 468-entry bilingual acoustic keyword lexicon, 26 ready-to-copy preset combos, and installable Agent `SKILL.md` for Seed Audio 1.5.**

## Quick Links

- **Four-Pillar Rules & Length Guidelines**: [`docs/rules/README.md`](../docs/rules/README.md) (`Voice` · `Music` · `SFX` · `Ambience`)
- **Four-Pillar Keyword Lexicon & Preset Combos (468 entries)**: [`docs/keywords/README.md`](../docs/keywords/README.md)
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
