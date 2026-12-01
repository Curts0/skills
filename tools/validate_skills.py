# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "skills-ref @ git+https://github.com/agentskills/agentskills.git@83021e2be457a9b6679148719c1f6074f0ad975e#subdirectory=skills-ref",
# ]
# ///

import argparse
import sys
from pathlib import Path

from skills_ref import validate


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Agent Skills folders.")
    parser.add_argument(
        "folders", nargs="*", type=Path, help="Skill folders (default: all repo skills)"
    )
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parents[1]
    folders = args.folders or sorted(
        skill_file.parent for skill_file in repo_root.glob("*/SKILL.md")
    )
    if not folders:
        print("No skill folders found in the repository root.", file=sys.stderr)
        return 1

    failed = False
    for folder in folders:
        problems = validate(folder.resolve())
        if problems:
            failed = True
            for problem in problems:
                print(f"{folder.name}: {problem}", file=sys.stderr)
        else:
            print(f"Valid skill: {folder.name}")

    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
