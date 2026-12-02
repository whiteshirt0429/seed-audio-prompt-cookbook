#!/usr/bin/env python3
"""Repository governance validator:
1. Validates data/lexicon/*.yaml, data/rules.yaml, data/presets.yaml, and data/templates/*.yaml structure.
2. Checks internal relative Markdown links.
3. Scans tracked files for accidental credential tokens and verifies generated docs are in sync.
"""
from __future__ import annotations

from pathlib import Path
import re
import subprocess
import sys
import yaml

ROOT = Path(__file__).resolve().parent.parent

SECRET_PATTERNS = [
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"ghp_[A-Za-z0-9]{36}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
]


def check_yaml_schemas() -> list[str]:
    errs = []
    for p in sorted((ROOT / "data" / "lexicon").glob("*.yaml")):
        d = yaml.safe_load(p.read_text(encoding="utf-8"))
        for req in ("id", "title_zh", "title_en", "placement", "writing_tip", "groups"):
            if req not in d:
                errs.append(f"{p.name}: missing '{req}'")
        for g in d.get("groups", []):
            if g.get("tier") not in ("core", "common", "specialized"):
                errs.append(f"{p.name}: invalid tier '{g.get('tier')}'")
            for kw in g.get("keywords", []):
                if not kw.get("zh") or not kw.get("en"):
                    errs.append(f"{p.name}: keyword missing zh/en")
                extra = set(kw.keys()) - {"zh", "en", "usage"}
                if extra:
                    errs.append(f"{p.name}: unexpected keys {sorted(extra)} in keyword '{kw.get('zh')}' (quote commas!)")
    rules_file = ROOT / "data" / "rules.yaml"
    if not rules_file.exists():
        errs.append("data/rules.yaml missing")
    else:
        rd = yaml.safe_load(rules_file.read_text(encoding="utf-8"))
        for req in ("pillars", "global_specs"):
            if not rd.get(req):
                errs.append(f"data/rules.yaml: missing '{req}'")
        for pil in rd.get("pillars", []):
            for b in pil.get("budgets", []):
                for req in ("slot", "scope", "target", "limit"):
                    if not b.get(req):
                        errs.append(f"data/rules.yaml ({pil.get('id')}): budget missing '{req}'")
    presets_file = ROOT / "data" / "presets.yaml"
    if not presets_file.exists():
        errs.append("data/presets.yaml missing")
    for p in sorted((ROOT / "data" / "templates").glob("*.yaml")):
        td = yaml.safe_load(p.read_text(encoding="utf-8"))
        for req in ("id", "slug", "category", "title_zh", "title_en", "mode", "duration_hint", "skeleton_zh", "pillars_focus", "prompt_zh", "prompt_en"):
            if req not in td:
                errs.append(f"{p.name}: missing '{req}'")
        pf = td.get("pillars_focus", {})
        for k in ("voice", "music", "sfx", "ambience"):
            if not pf.get(k):
                errs.append(f"{p.name}: pillars_focus missing '{k}'")
    return errs


def check_markdown_links() -> list[str]:
    errs = []
    link_pat = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    for md in ROOT.rglob("*.md"):
        text = md.read_text(encoding="utf-8")
        for m in link_pat.finditer(text):
            target = m.group(1).split("#")[0].strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "../../issues")):
                continue
            resolved = (md.parent / target).resolve()
            if not resolved.exists():
                errs.append(f"{md.relative_to(ROOT)} -> broken link '{target}'")
    return errs


def check_no_credential_tokens() -> list[str]:
    errs = []
    for p in ROOT.rglob("*"):
        if not p.is_file() or ".git" in p.parts or p.name == "validate_repo.py":
            continue
        try:
            txt = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for pat in SECRET_PATTERNS:
            if pat.search(txt):
                errs.append(f"{p.relative_to(ROOT)}: matched credential token pattern '{pat.pattern}'")
    return errs


def main() -> int:
    errors = []
    errors.extend(check_yaml_schemas())
    errors.extend(check_markdown_links())
    errors.extend(check_no_credential_tokens())
    chk = subprocess.run([sys.executable, str(ROOT / "scripts/build.py"), "--check"], capture_output=True, text=True)
    if chk.returncode != 0:
        errors.append(chk.stderr.strip() or "build.py --check failed")

    if errors:
        for e in errors:
            print("[ERROR]", e, file=sys.stderr)
        return 1
    print("VALIDATE_REPO_OK: YAML schemas, Markdown links, build sync, and secret scan all passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
