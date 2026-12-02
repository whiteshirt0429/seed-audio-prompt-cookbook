---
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
