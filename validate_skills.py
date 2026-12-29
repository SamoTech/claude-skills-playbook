#!/usr/bin/env python3
"""Validate all 60 Claude Skills, fixtures, and ready-to-upload ZIP packages."""
import os, re, sys, zipfile, yaml

ROOT = os.path.dirname(os.path.abspath(__file__))
CATEGORIES = [
    "01-administration",
    "02-email-and-clients",
    "03-sales-and-marketing",
    "04-finance",
    "05-research-and-documents",
    "06-project-and-quality",
]
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
RESERVED = ("claude", "anthropic")

errors = []
skills_checked = 0
zips_checked = 0
fixtures_checked = 0

for cat in CATEGORIES:
    cat_dir = os.path.join(ROOT, cat)
    if not os.path.isdir(cat_dir):
        errors.append(f"Missing category directory: {cat}")
        continue
    skill_dirs = sorted(d for d in os.listdir(cat_dir) if os.path.isdir(os.path.join(cat_dir, d)))
    if len(skill_dirs) != 10:
        errors.append(f"{cat}: expected 10 skills, found {len(skill_dirs)}")
    for folder in skill_dirs:
        sdir = os.path.join(cat_dir, folder)
        sfile = os.path.join(sdir, "SKILL.md")
        if not os.path.isfile(sfile):
            errors.append(f"{cat}/{folder}: missing SKILL.md")
            continue
        with open(sfile, "r", encoding="utf-8") as f:
            raw = f.read()
        lines = raw.splitlines()
        if len(lines) > 500:
            errors.append(f"{folder}: exceeds 500 lines ({len(lines)})")
        m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", raw, re.S)
        if not m:
            errors.append(f"{folder}: invalid or missing YAML frontmatter")
            continue
        try:
            fm = yaml.safe_load(m.group(1))
        except Exception as e:
            errors.append(f"{folder}: YAML parse error: {e}")
            continue
        name = fm.get("name", "")
        desc = fm.get("description", "")
        if name != folder:
            errors.append(f"{folder}: YAML name '{name}' != folder '{folder}'")
        if not NAME_RE.match(name) or len(name) > 64:
            errors.append(f"{folder}: invalid name '{name}'")
        if any(r in name for r in RESERVED):
            errors.append(f"{folder}: name contains reserved word")
        if not isinstance(desc, str) or not desc.strip() or len(desc) > 1024:
            errors.append(f"{folder}: invalid description length ({len(str(desc))})")
        if "<" in desc or ">" in desc:
            errors.append(f"{folder}: XML/angle bracket found in description")
        skills_checked += 1

        # Check fixture
        fix = os.path.join(sdir, "fixtures", "sample-input.md")
        if not os.path.isfile(fix) or os.path.getsize(fix) < 20:
            errors.append(f"{folder}: missing or empty fixtures/sample-input.md")
        else:
            fixtures_checked += 1

        # Check ready-to-upload zip structure (<name>/SKILL.md at root)
        zpath = os.path.join(ROOT, "ready-to-upload", f"{name}.zip")
        if not os.path.isfile(zpath):
            errors.append(f"{folder}: missing ready-to-upload/{name}.zip")
        else:
            with zipfile.ZipFile(zpath) as zf:
                znames = zf.namelist()
                expected_entry = f"{name}/SKILL.md"
                if znames != [expected_entry]:
                    errors.append(f"{folder}: zip entries {znames} != [{expected_entry}]")
                else:
                    zips_checked += 1

if errors:
    print(f"FAIL: {len(errors)} error(s):")
    for e in errors:
        print("  -", e)
    sys.exit(1)

print(f"PASS: {skills_checked}/60 skills, {zips_checked}/60 ZIPs, {fixtures_checked}/60 fixtures validated.")
