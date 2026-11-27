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

# Hooks: hooks.json exists, every file a command names exists, and the README lists it.
hooks_json = ROOT / "hooks/hooks.json"
if not hooks_json.exists():
    errors.append("hooks/hooks.json missing (the SessionStart hook is part of the plugin)")
else:
    hooks = json.loads(hooks_json.read_text())
    for groups in hooks.get("hooks", {}).values():
        for group in groups:
            for hook in group.get("hooks", []):
                for ref in re.findall(r"\$\{CLAUDE_PLUGIN_ROOT\}/([^\"'\s]+)", hook.get("command", "")):
                    if not (ROOT / ref).exists():
                        errors.append(f"hooks/hooks.json: command names {ref}, which does not exist")
    if "hooks" not in readme_versions:
        errors.append("README.md: hooks missing from the status table")

# The number of rules named in the text matches the rules in the coordinator.
coordinator = (ROOT / "skills/design-project-coordinator/SKILL.md").read_text(encoding="utf-8")
rules_section = coordinator.split("## Rules", 1)[1].split("\n## ", 1)[0] if "## Rules" in coordinator else ""
rule_count = len(re.findall(r"^\d+\. \*\*", rules_section, re.M))
words = {"twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15, "sixteen": 16, "seventeen": 17}
for md in sorted(list(ROOT.glob("skills/**/*.md")) + list(ROOT.glob("agents/*.md")) + list(ROOT.glob("hooks/*.md"))):
    text = md.read_text(encoding="utf-8")
    for n in re.findall(r"\b(\d+|twelve|thirteen|fourteen|fifteen|sixteen|seventeen) rules\b", text, re.I):
        value = int(n) if n.isdigit() else words[n.lower()]
        if value != rule_count:
            errors.append(f"{md.relative_to(ROOT)}: names {n} rules, the coordinator has {rule_count}")

# The install section must not describe the old menu alone.
install = readme.split("## Install", 1)[1].split("\n## ", 1)[0] if "## Install" in readme else ""
if not install:
    errors.append("README.md: no Install section")
elif "Customize >" in install and "Plugins**" not in install:
    errors.append("README.md: Install names only the old Customize menu")

# The auditor's copy of the tells list must match design-ui's.
ui_tells = ROOT / "skills/design-ui/references/tells.md"
audit_tells = ROOT / "skills/design-audit/references/tells.md"
if ui_tells.exists() and (not audit_tells.exists() or audit_tells.read_bytes() != ui_tells.read_bytes()):
    errors.append("skills/design-audit/references/tells.md differs from design-ui's; copy it again")

# A skill links only inside its own folder (skills can be installed one by one).
for md in sorted(ROOT.glob("skills/*/**/*.md")):
    skill_dir = ROOT / "skills" / md.relative_to(ROOT / "skills").parts[0]
    for target in re.findall(r"\]\(([^)#\s]+)\)", md.read_text(encoding="utf-8")):
        if re.match(r"^[a-z]+:", target):
            continue
        if skill_dir.resolve() not in (md.parent / target).resolve().parents:
            errors.append(f"{md.relative_to(ROOT)}: link {target} leaves the skill folder")
    for path in re.findall(r"`(skills/[\w-]+/[^`]+)`", md.read_text(encoding="utf-8")):
        errors.append(f"{md.relative_to(ROOT)}: plugin path `{path}` will not resolve from the project folder")

# The coordinator version named in the status agent and the auditor matches the coordinator.
coord_version = re.search(r'^\s+version:\s*"?([^"\n]+)"?', coordinator, re.M).group(1)
for rel in ("agents/design-status.md", "skills/design-audit/SKILL.md"):
    for stated in re.findall(r"current coordinator version(?: is|,) ([\d.]+)", (ROOT / rel).read_text(encoding="utf-8"), re.I):
        if stated.rstrip(".") != coord_version:
            errors.append(f"{rel}: names coordinator {stated}, the coordinator is {coord_version}")

# The changelog has an entry for this version.
changelog = ROOT / "CHANGELOG.md"
if not changelog.exists() or f"## {version}" not in changelog.read_text(encoding="utf-8"):
    errors.append(f"CHANGELOG.md: no entry '## {version}'")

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
