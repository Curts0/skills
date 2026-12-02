---
name: reframe
description: Reset thinking on a stuck problem and suggest genuinely different solutions. Use when the user and an LLM are in a rut, looping on the same approach, or being inefficient. Restate the real goal, challenge assumptions, and offer 2-3 different solutions.
---

# Reframe

Reset thinking on a stuck problem. This is a pause button, not a solver. Stop patching the current approach, restate what we are actually trying to solve, and suggest 2-3 genuinely different solutions.

## When To Use It

- The user says they are stuck, in a rut, or looping.
- The same approach has been tried and failed more than once.
- The work is getting inefficient, with many small fixes and no progress.
- The user asks for a fresh look, a different angle, or outside-the-box thinking.

## How To Reframe

Report in chat, briefly. Do not build anything until the user picks one of the new options.

1. Restate the problem in one sentence: what are we actually trying to achieve, not how we are trying to do it?
2. Summarize the rut: what have we tried, what failed, and why, with evidence, not vibes. Name the point where it keeps failing.
3. List the assumptions, and split them into real constraints versus assumed ones. Ask: what if we remove one?
4. Challenge the LLM's own prior suggestions. Do not defend them. Say plainly where the current approach is the problem.
5. Offer 2-3 genuinely different solutions, not variations on the same one. Include the dumb simple one, the manual one, or the do-nothing one when they fit.
6. Rank them by effort, risk, and payoff. Name the cheapest test that would tell us which one works.
7. Ask one focused question, then stop. Do not keep generating fixes.

## Reframe Tricks

Use one or two of these, not all of them every time.

- First principles: what is the smallest thing that has to be true?
- Inversion: what would make this worse, then do the opposite.
- Change the who, what, or where: a different tool, a different person, a different place in the pipeline.
- 10x and 0.1x: what if this had to be 10 times faster, or 10 times simpler?
- Analogy: how would this be solved in a totally different domain?
- Remove a constraint: what if the deadline, the tool, or the format was not fixed?

## Rules

- The new solutions must be genuinely different from each other and from the current approach. A tweak is not a reframe.
- Keep it short. A reframe that is longer than the problem is part of the rut.
- Say what is still unknown, and what test would resolve it cheapest.
- Do not build, file, or run anything on the back of a reframe until the user picks an option.
