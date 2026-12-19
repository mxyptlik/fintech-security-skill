"""Check the skill's structure: SKILL.md front matter, local Markdown links and the pinned playbook copy."""
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "fintech-security"
PLAYBOOK = SKILL / "references" / "playbook"


def front_matter(text):
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with front matter")
    block = text[4:text.index("\n---", 4)]
    name = re.search(r"^name: (.+)$", block, re.MULTILINE)
    desc = re.search(r"^description: (?:>-\n)?((?:.|\n)+)", block, re.MULTILINE)
    if not name or not desc:
        raise ValueError("front matter needs name and description")
    description = " ".join(line.strip() for line in desc[1].splitlines())
    return name[1].strip(), description


def check():
    errors = []
    try:
        name, description = front_matter((SKILL / "SKILL.md").read_text(encoding="utf-8"))
        if name != SKILL.name or not re.fullmatch(r"[a-z0-9-]{1,64}", name):
            errors.append("SKILL.md name must match the folder and use lowercase letters, digits and hyphens")
        if not 1 <= len(description) <= 1024:
            errors.append(f"SKILL.md description is {len(description)} characters; the limit is 1024")
    except (OSError, ValueError) as exc:
        errors.append(f"SKILL.md: {exc}")

    catalog = json.loads((PLAYBOOK / "catalog.yaml").read_text(encoding="utf-8"))
    for control, path in catalog.items():
        if not (PLAYBOOK / path).is_file():
            errors.append(f"catalog: {control} points to missing {path}")

    upstream = (SKILL / "references" / "UPSTREAM.md").read_text(encoding="utf-8")
    if not re.search(r"`[0-9a-f]{40}`", upstream):
        errors.append("UPSTREAM.md must record the full pinned commit")

    checked = 0
    for path in ROOT.rglob("*.md"):
        relative = path.relative_to(ROOT)
        if any(part.startswith(".") or part == "outreach" for part in relative.parts):
            continue
        for target in re.findall(r"\]\(([^)\s]+)\)", path.read_text(encoding="utf-8")):
            url = urlsplit(target)
            if url.scheme or url.netloc or not url.path:
                continue
            checked += 1
            dest = (path.parent / unquote(url.path)).resolve()
            if ROOT not in dest.parents or not dest.exists():
                errors.append(f"{relative.as_posix()}: missing local target {target}")
    return errors, len(catalog), checked


if __name__ == "__main__":
    errors, controls, links = check()
    if errors:
        sys.exit("\n".join(errors))
    print(f"Skill OK: front matter valid, {controls} catalog controls present, {links} local links resolve.")
