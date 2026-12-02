---
name: repo-summary
description: Summarize an inherited repository so the user can understand it quickly. Use when inheriting an unfamiliar Fabric, dbt, Python, or LLM-generated adhoc project. Give a quick overview first, then a deep dive only when asked.
---

# Repo Summary

Summarize a repo the user just inherited. Start with a quick overview. Do a deep dive only when the user asks for it, and only for the area they name.

## Quick Overview First

Report in chat, briefly. Cover only what you can establish from the repo.

- What it does, in one paragraph, in plain language, and who uses it.
- Stack: Fabric, dbt, Python, and how they connect. Name the packages and services that actually matter, not every dependency.
- How to run it: the one command, notebook, pipeline, or `dbt build` to start with.
- Map: entry points, top-level folders and what each is for, and data flow in a few lines — where data comes from, and where it lands.
- Risks at a glance: no tests, no README, hardcoded secrets or values, fragile dependencies.
- What you did not check, and what would break first if you tried to run it.

Do not save a file unless the user asks. Do not claim you ran something you only read.

## Deep Dive, Only When Asked

Ask which area to go deep on, or take the one the user names. Do not do all of them by default.

### Fabric

- Workspaces, lakehouses, warehouses, semantic models, notebooks, and pipelines.
- Direct Lake vs Import, and where the data actually lives.
- Capacity, refresh, and scheduling, if the repo shows them.

### dbt

- Sources, staging, intermediate, and marts models, and how they connect.
- Tests, macros, docs, and profiles. Say what `dbt build` actually runs.
- Which models are load-bearing, and which are unused or broken.

### Python

- Entry points, scripts in `tools/`, and how the code talks to Fabric, Snowflake, SAP, Omni, or a REST API.
- Dependencies, config, and secrets handling. Flag anything hardcoded.
- Use the preferred packages from `python-project-setup` when describing what the code should have used.

### LLM-Generated Adhoc Projects

- Check these harder than a normal repo. LLM-generated code often looks right and does not run.
- Flag: no tests, hallucinated APIs or packages, hardcoded values, inconsistent style, no README, and duplicate logic.
- Verify by running it when the user asks, or say plainly: read only, not run. List what would break first.

## How To Read A Repo

- Read README, `pyproject.toml` / requirements, `dbt_project.yml`, config, and git log first, before diving into code.
- Ignore generated output: `.venv`, `node_modules`, build output, and `target/`.
- Trace one real run end to end, not every branch.
- Cite files and paths for claims. Say "unknown" when the repo does not show it, and list the questions to ask the previous owner.
- Keep the overview short. Expand only when the user asks for a deep dive, or when a short answer would hide an important risk.
