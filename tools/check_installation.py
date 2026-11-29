"""Check the portable skill folder; this does not invoke an agent or a model."""

import argparse
import re
from pathlib import Path


def check(folder):
    source = folder / "SKILL.md"
    text = source.read_text()
    if not text.startswith("---\n") or "name: business-expert\n" not in text.split("---", 2)[1]:
        raise ValueError("Missing business-expert skill metadata")
    for target in re.findall(r"\]\(([^)]+)\)", text):
        if not target.startswith(("https://", "http://", "#")):
            resolved = (folder / target).resolve()
            if not resolved.is_relative_to(folder.resolve()) or not resolved.is_file():
                raise ValueError(f"Missing or external reference: {target}")
    return "Skill metadata and local references are valid"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, nargs="?", default=Path("skills/business-expert"))
    print(check(parser.parse_args().folder))
