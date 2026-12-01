---
name: python-project-setup
description: Set up a new Python project the way this user likes it. Use when creating a new Python repository, script, CLI tool, API service, or data project, and when choosing Python version, tooling, layout, and preferred packages.
---

# Python Project Setup

Set up a new Python project from the user's preferred defaults. Ask the three questions first, then scaffold from the defaults below. Do not guess a framework or a package the user did not pick.

## Ask First

1. What kind of project is this — a one-off script, a CLI tool, a FastAPI service, a data pipeline, or a library?
2. What does it need to talk to — Fabric, Snowflake, SAP, Omni, a REST API, or nothing yet?
3. Is there an existing repo layout or tooling to follow, or is this a fresh start?

If the user already answered one of these, do not ask it again.

## Python And Package Management

- Use the latest stable Python. Check at scaffold time; do not hard-code an old version.
- Use `uv` for Python version and package management.
- Start with the standard library. Add a third-party package only when the job calls for it.

## Preferred Packages

Use this table. If a job is not listed, use the standard library first, then ask.

| Job | Preferred package |
| --- | --- |
| Styling and formatting | `ruff`, following PEP8 |
| Testing | `pytest` |
| API calling, and APIs and services | `httpx` |
| Small data projects | `pandas` |
| Bigger data projects | `pyarrow` |
| Microsoft auth | `msal` |
| Fabric and semantic models | `sempy`, `fabric` |
| HTTP service | `fastapi` with `uvicorn` |
| API payload and config validation | `pydantic` |
| Local secrets and config | `python-dotenv`, never commit the `.env` file |

Notes:
- `ruff` replaces `flake8` here.
- `httpx` is the preferred API client, not `requests`.
- `pandas` wins for small data work; use `pyarrow` when the data gets bigger.
- `PyTabular` is the user's own package for tabular models; use it when the work is a tabular model.

## Layout

- Put project utilities in a root-level `tools/` directory by default. Use a descriptive `snake_case` filename such as `tools/compare_exports.py`.
- Start with one script per task. Make input and output paths explicit, and include a usage example that runs from the project root, such as `python tools/compare_exports.py before.csv after.csv`.
- Keep the layout flat and simple unless the project grows into a library or a service, then move to a `src/` layout.

## Coding Style

- Keep code short, simple, and easy to read.
- Prefer straightforward implementations over abstract or overly flexible designs.
- Use a fail-fast approach.
- Avoid verbose error handling and excessive `try`/`except` blocks unless the codebase or risk calls for it.
- Use `argparse` for command-line arguments and `pathlib` for file paths.
- Add comments only when they clarify non-obvious logic.

## Verify Before Finishing

- When building a script, run it on a representative input and check the output.
- If it writes files, use a temporary output location for verification.
- Run `pytest` and `ruff` before calling the setup done. Fix what they flag, or say plainly what is left.
- Do not add packages, services, or scaffolding the user did not ask for.
