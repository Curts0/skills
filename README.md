# Skills

- [Work With Me](work-with-me/SKILL.md) captures communication, teaching, coding, and research preferences.
- [Iteration Retrospective](iteration-retrospective/SKILL.md) identifies recurring project work worth scripting.
- [Python Project Setup](python-project-setup/SKILL.md) sets up a new Python project with the user's preferred packages, tooling, and layout.
- [Repo Summary](repo-summary/SKILL.md) summarizes an inherited repo of any kind, quick overview first, deep dive on request.
- [Reframe](reframe/SKILL.md) resets thinking on a stuck problem and suggests 2-3 genuinely different solutions.
- [Consolidate](consolidate/SKILL.md) consolidates many similar scripts into one parameterized file plus a YAML config, with output proven unchanged.

## Validate the skills

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then run from the repository root.

```sh
uv run tools/validate_skills.py
```

This checks each top-level skill folder with a `SKILL.md` using the [Agent Skills reference validator](https://agentskills.io/specification#validation). The script pins the validator to an upstream commit, and `uv` installs its dependencies in an isolated environment. The first run needs network access to fetch dependencies.

To check one skill, pass its folder.

```sh
uv run tools/validate_skills.py iteration-retrospective
```

A failing check prints the validation errors and exits with status 1. The validator checks the skill format and naming rules. Testing how a skill behaves requires invoking it with a representative task.
