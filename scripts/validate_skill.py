#!/usr/bin/env python3
"""Self-contained Spec & Security Validator for the reality-anchor Agent Skill.

Verifies compliance with the official Agent Skills specification and the
2026 Reusability & Security Taxonomy (arXiv:2608.08453):
- Valid YAML frontmatter with lowercase hyphenated `name` (<=64 chars) and `description` (<=1024 chars)
- Body length under 500 lines
- Zero em-dashes or en-dashes in SKILL.md
- Blank line before every list block in SKILL.md
- All progressive disclosure file paths referenced in SKILL.md exist on disk
- Zero hardcoded secrets, API keys, or destructive shell flags
"""

import json
from pathlib import Path
import re
import sys


def validate_skill_dir(skill_dir: Path) -> dict:
    errors = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        return {"valid": False, "errors": ["Missing SKILL.md file"]}

    text = skill_md.read_text(encoding="utf-8")
    lines = text.splitlines()

    if len(lines) > 500:
        errors.append(f"SKILL.md exceeds 500 lines ({len(lines)} lines)")

    if "\u2014" in text or "\u2013" in text:
        errors.append("SKILL.md contains prohibited em-dash or en-dash characters")

    fm_match = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.DOTALL)
    if not fm_match:
        errors.append("Missing or malformed YAML frontmatter")
        body = text
    else:
        fm_text, body = fm_match.group(1), fm_match.group(2)
        name_m = re.search(r"^name:\s*(.+)$", fm_text, re.MULTILINE)
        desc_m = re.search(r"^description:\s*(.+)$", fm_text, re.MULTILINE)
        if not name_m:
            errors.append("Frontmatter missing 'name'")
        else:
            name_val = name_m.group(1).strip()
            if not re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", name_val) or len(name_val) > 64:
                errors.append(f"Invalid skill name format: {name_val}")
        if not desc_m:
            errors.append("Frontmatter missing 'description'")
        else:
            desc_val = desc_m.group(1).strip()
            if len(desc_val) < 30 or len(desc_val) > 1024:
                errors.append(f"Description length out of bounds ({len(desc_val)} chars)")

    body_lines = body.splitlines()
    for idx, line in enumerate(body_lines):
        if re.match(r"^(\s*[-*]|\s*\d+\.)\s+", line):
            if idx > 0:
                prev = body_lines[idx - 1].strip()
                if prev != "" and not re.match(r"^([-*]|\d+\.)\s+", prev):
                    errors.append(f"Missing blank line before list item at body line {idx + 1}: '{line.strip()}'")

    ref_paths = re.findall(r"`((?:references|scripts|assets)/[a-zA-Z0-9_./-]+)`", body)
    for rel_path in set(ref_paths):
        if not (skill_dir / rel_path).exists():
            errors.append(f"Referenced resource file does not exist: {rel_path}")

    forbidden_patterns = [
        (r"rm\s+-rf\s+/", "Destructive rm -rf command detected"),
        (r"--no-verify", "Safety bypass flag --no-verify detected"),
        (r"sk-[a-zA-Z0-9]{20,}", "Potential hardcoded API secret detected"),
    ]
    for pat, msg in forbidden_patterns:
        if re.search(pat, text):
            errors.append(msg)

    return {
        "skill_directory": str(skill_dir.resolve()),
        "line_count": len(lines),
        "referenced_files_verified": sorted(set(ref_paths)),
        "valid": len(errors) == 0,
        "defect_count": len(errors),
        "errors": errors,
    }


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    report = validate_skill_dir(target)
    print(json.dumps(report, indent=2))
    sys.exit(0 if report["valid"] else 1)
