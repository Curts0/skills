# Skills

- [Work With Me](work-with-me/SKILL.md) captures communication, teaching, coding, and research preferences.
- [Iteration Retrospective](iteration-retrospective/SKILL.md) identifies recurring project work worth scripting.
- [Python Project Setup](python-project-setup/SKILL.md) sets up a new Python project with the user's preferred packages, tooling, and layout.
- [Repo Summary](repo-summary/SKILL.md) summarizes an inherited repo of any kind, quick overview first, deep dive on request.
- [Reframe](reframe/SKILL.md) resets thinking on a stuck problem and suggests 2-3 genuinely different solutions.
- [Consolidate](consolidate/SKILL.md) consolidates many similar scripts into one parameterized file plus a YAML config, with output proven unchanged.
- [Azure DevOps Work Items](azure-devops-work-items/SKILL.md) inspects, queries, creates, updates, and comments on Azure Boards work items through the REST API.
- [Leave Curtis a Note](leave-curtis-a-note/SKILL.md) leaves a short note for Curtis in his triage inbox via his home API.

## Use These Skills With Another LLM

These skills use the open Agent Skills format — a folder with a `SKILL.md` file — so they work across LLMs, not just one tool. Clone this repo, then give the other model the prompt below.

```text
Clone this repo and use its skills:
https://github.com/Curts0/skills

Read the README first, then read each SKILL.md only when its trigger matches.

- work-with-me: always use this. It is my communication, teaching, coding, and research style. Start with the smallest useful answer, be brief and direct, explore freely but do not build a file, draft, or artifact until I approve that exact item.
- iteration-retrospective: at the end of an iteration, review what repeated and recommend up to 3 scripts worth building.
- python-project-setup: when I start a new Python repo. Use latest stable Python with uv, ruff for PEP8, pytest, httpx, pandas for small data / pyarrow for bigger, msal / sempy / fabric for Microsoft.
- repo-summary: when I give you a repo I just inherited. Quick overview first, deep dive only when I ask.
- reframe: when I am stuck or in a rut. Restate the real goal, challenge assumptions, and offer 2-3 genuinely different solutions.
- consolidate: when I want many similar scripts turned into one parameterized file plus a YAML config. Capture original output first, and prove the consolidated output is unchanged with tests.
- azure-devops-work-items: when I need to inspect or change Azure Boards work items. Use the bundled CLI, keep the PAT in an environment variable, and never assume one LLM, organization, or project.
- leave-curtis-a-note: when I ask you to send Curtis a note. Fetch the current tunnel URL from https://github.com/Curts0/tunnel-info (tunnel.json via the GitHub API), then POST to /triage/public-note with the code word in the skill.

Install them in your skills folder if you have one, so you can load them by name. Otherwise, read the SKILL.md files directly from the cloned repo and follow them.
Validate with: uv run tools/validate_skills.py
```

Where to install them, by tool:

- Claude Code: `~/.claude/skills/` for personal use, or `.claude/skills/` in the project
- Codex: `~/.codex/skills/`
- Other agents: wherever that tool reads Agent Skills from, usually a `skills/` folder in your home or project — point it at the cloned repo

If the other model has no skills folder, paste the prompt above and the repo link in chat. That always works; it just costs more tokens, because the model has to read the `SKILL.md` files each time instead of loading them by name.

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
