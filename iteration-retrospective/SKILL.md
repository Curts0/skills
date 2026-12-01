---
name: iteration-retrospective
description: Review a completed project iteration to identify and rank repeated work worth turning into scripts. Use at the end of an iteration or when asked which recurring project tasks are worth automating.
---

# Iteration Retrospective

Review the current iteration and recommend up to three scripts that would make the next iteration easier.

1. Use the available conversation and relevant repository evidence from the current iteration. Include earlier examples the user provides. When context is sparse, state what you reviewed and cite only observed instances of repetition.
2. Look for repeated mechanical steps with stable inputs, rules, and outputs. A script can prepare data for decisions that still need human judgment. Skip one-off work and any work whose rules are still changing enough to make a script costly to maintain.
3. Check the repository for existing scripts or commands that cover each candidate. If one already does the job, suggest reusing it. If extending an existing helper is worthwhile, scope the candidate to the missing behavior.
4. Rank the viable candidates by how often the work is likely to recur, the time or errors the script could save, and the effort to build and maintain it. Explain the expected benefit using the evidence you have.

Report in chat. For each ranked candidate, give a short title, the repeated task with concrete evidence, the proposed inputs, outputs, and file path, and why it earned its rank. Mention any existing helper worth reusing. If nothing warrants a new or extended script, say so briefly. Build a script only on a separate request.

## Project Script Defaults

Use these defaults when proposing or building a script. Follow the project's established tooling conventions when they cover the task.

- Put project utilities in a root-level `tools/` directory by default. Use a descriptive `snake_case` filename such as `tools/compare_exports.py`.
- Prefer Python and use the project's supported Python version. Start with the standard library, using `argparse` for command-line arguments and `pathlib` for file paths. Manage any needed third-party dependencies through the project's existing Python tooling.
- Start with one script per task. Make input and output paths explicit, and include a usage example that runs from the project root, such as `python tools/compare_exports.py before.csv after.csv`.
- When building a script, run it on a representative input and check the output. If it writes files, use a temporary output location for verification.
