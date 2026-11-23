#!/usr/bin/env python3
"""Consistency checks for the Hard Hat plugin. Standard library only.

Run from anywhere: python3 scripts/check.py
Exit code 0 when everything passes, 1 otherwise.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# claude.ai rejects unknown SKILL.md frontmatter keys (model, effort, ...).
SKILL_KEYS = {"name", "description", "metadata", "license", "allowed-tools"}
DESCRIPTION_LIMIT = 200  # claude.ai skill description limit
errors = []


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append(f"{path.relative_to(ROOT)}: no frontmatter")
        return {}, text
    fields = {}
    for line in m.group(1).splitlines():
        top = re.match(r"^([A-Za-z][\w-]*):\s*(.*)$", line)
        if top:
            fields[top.group(1)] = top.group(2).strip().strip('"')
        ver = re.match(r'^\s+version:\s*"?([^"]+)"?\s*$', line)
        if ver:
            fields["metadata.version"] = ver.group(1)
    return fields, text


plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
version = plugin.get("version", "")
if not re.fullmatch(r"\d+\.\d+\.\d+", version):
    errors.append(f"plugin.json: version '{version}' is not x.y.z")

readme = (ROOT / "README.md").read_text(encoding="utf-8")
readme_versions = dict(re.findall(r"^\| `([\w-]+)` \| \w+ \| ([\d.]+) \|", readme, re.M))

for skill_md in sorted(ROOT.glob("skills/*/SKILL.md")):
    folder = skill_md.parent.name
    fm, text = frontmatter(skill_md)
    rel = skill_md.relative_to(ROOT)
    if fm.get("name") != folder:
        errors.append(f"{rel}: name '{fm.get('name')}' differs from folder '{folder}'")
    extra = set(k for k in fm if "." not in k) - SKILL_KEYS
    if extra:
        errors.append(f"{rel}: frontmatter keys {sorted(extra)} are not accepted on claude.ai")
    desc = fm.get("description", "")
    if not desc:
        errors.append(f"{rel}: description missing")
    elif len(desc) > DESCRIPTION_LIMIT:
        errors.append(f"{rel}: description is {len(desc)} characters (limit {DESCRIPTION_LIMIT})")
    sv = fm.get("metadata.version")
    if not sv:
        errors.append(f"{rel}: metadata.version missing")
    elif readme_versions.get(folder) != sv:
        errors.append(f"README.md: {folder} is {readme_versions.get(folder)}, SKILL.md says {sv}")
    for stated in re.findall(rf"skill: {folder} ([\d.]+)", text):
        if stated != sv:
            errors.append(f"{rel}: body names version {stated}, metadata says {sv}")

for agent in sorted(ROOT.glob("agents/*.md")):
    fm, _ = frontmatter(agent)
    rel = agent.relative_to(ROOT)
    if fm.get("name") != agent.stem:
        errors.append(f"{rel}: name '{fm.get('name')}' differs from file name")
    if not fm.get("model"):
        errors.append(f"{rel}: no model set; it would inherit the conversation's model")
    if agent.stem not in readme_versions:
        errors.append(f"README.md: agent {agent.stem} missing from the status table")

# Relative links inside the plugin must resolve.
for md in sorted(ROOT.glob("**/*.md")):
    if any(p in md.parts for p in (".git", "results", "dist")):
        continue
    for target in re.findall(r"\]\(([^)#\s]+)\)", md.read_text(encoding="utf-8")):
        if re.match(r"^[a-z]+:", target):
            continue
        if not (md.parent / target).exists():
            errors.append(f"{md.relative_to(ROOT)}: broken link {target}")

if errors:
    print("FAILED")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)
print(f"OK: hard-hat {version}, {len(list(ROOT.glob('skills/*/SKILL.md')))} skills, "
      f"{len(list(ROOT.glob('agents/*.md')))} agents")
