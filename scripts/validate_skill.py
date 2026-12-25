#!/usr/bin/env python3
"""Basic portable checks for a distributable Agent Skill."""
from pathlib import Path
import re
ROOT=Path(__file__).resolve().parents[1]
text=(ROOT/"SKILL.md").read_text(encoding="utf-8")
assert text.startswith("---\n"),"missing frontmatter"
_,front,body=text.split("---",2)
assert re.search(r"(?m)^name: [a-z0-9]+(?:-[a-z0-9]+)*$",front),"invalid name"
assert re.search(r"(?m)^description: .{20,}$",front),"missing description"
for path in re.findall(r"`((?:references|templates|checklists|scripts)/[a-zA-Z_0-9./-]+)`",body):
    assert (ROOT/path).exists(), f"Missing referenced file: {path}"
print("Skill frontmatter and direct file references validated.")
