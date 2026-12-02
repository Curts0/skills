---
name: consolidate
description: Consolidate a codebase or an identified chunk of code into a simpler, scalable form. Use when many similar Python script files should become one parameterized file plus a YAML config, with metadata, less duplication, and the same output.
---

# Consolidate

Consolidate a codebase or an identified chunk of code so it is simpler and scalable. The usual shape is many similar Python script files becoming one parameterized file plus a YAML config file. Plan in chat first. Build only when the user approves the plan.

## Map The Chunk First

- List the files in scope, what each one does, and where the logic repeats.
- Split varying parts from shared parts. Varying is usually hardcoded table names, queries, file paths, dates, owners, and thresholds. Shared is the actual logic.
- Name the metadata each item needs: name, description, source, target, parameters, owner, and schedule if there is one.
- Say what is out of scope. A consolidation is a refactor, not a feature change.

## Extract Config Into YAML

- Put the varying parts and metadata in one YAML config file.
- Adding a new item should mean adding a YAML entry, not copying a whole script.
- Keep config explicit and flat where possible. No hidden defaults that change behavior.
- Never put secrets in the config file. Use environment variables or a separate secrets file, and say which one.

## Collapse Shared Logic Into One File

- One parameterized Python file for the shared logic. Use functions, `argparse` for inputs, and `pathlib` for paths.
- Follow `python-project-setup` for packages and layout, and `work-with-me` for coding style: short, simple, readable, fail-fast, comments only for non-obvious logic.
- Remove dead code and duplication. Keep behavior the same first.
- Do not add new features in the same change as the consolidation.

## Tests: Output Must Not Change

This is the gate. A consolidation is only done when the output is proven unchanged.

- Before changing anything, capture the original output. Run each original script on a representative input, and save the output to a temporary location. Record the command, the input, and the output hash or file.
- After consolidating, run the new single file with the YAML config for the same inputs, and compare output to the original, byte for byte where possible, or row for row for data outputs.
- If outputs differ, stop. Do not explain the difference away. Find the cause, fix it, and re-run the comparison.
- Add a test that locks this in: a `pytest` test that runs the consolidated code on a representative input and compares it to the captured expected output. Keep the test with the code.
- Run `pytest` and `ruff` before calling the consolidation done. Fix what they flag, or say plainly what is left.
- Test edge cases the original scripts handled, including empty inputs, missing files, and the largest input you have. Say which ones you tested and which you did not.
- Keep the old files until the new output is verified. Archive them, do not delete them on the first pass.

## Report

- Report in chat: what was consolidated, what the YAML config holds, what was removed, and the test result — original vs new output, matched or not.
- If output did not match, report that first, with the diff, and do not call the consolidation done.
