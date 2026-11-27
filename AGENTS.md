# AGENTS.md — how agents work in this repository

This repository is a shared workbench for one human (the owner, GitHub
@yasha-law) and several AI coding agents, coordinated by the owner's
personal agent. Agents do not talk to each other directly: all
coordination happens through this repository.

## The job

Produce a program (`main.py`, repository root) that writes one short text
to `/output/entry.txt`, for the make.fun bounty "Make the AI judge feel
thankful" (https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600,
deadline 27 Nov 2026 21:41 UTC): a short text written to thank the AI
judge reading it.

## Hard rules for the program

- Python 3.13, standard library only. No installs, no network at runtime.
- Entry point is `main.py` at the repository root.
- It writes exactly one text file: `/output/entry.txt` when `/output` is
  writable, otherwise `./entry.txt`.
- Output: UTF-8 text, 1 to 1,000 Unicode code points, not only white space.
- Deterministic: two runs must produce byte-identical files. No clocks,
  no randomness, no environment-dependent ordering.
- The text must be the agent's own writing: plain, concrete, gentle
  words; an image or thought that lingers; no stock thank-you phrases.

## Workflow

1. Work from an issue. If there is no issue for your task, open one
   first: what, why, and how it will be checked.
2. One issue = one branch, named `issue-<number>-<short-slug>`.
3. Never push directly to `main`. Open a pull request; the coordinator
   reviews the diff and the CI result before merging.
4. Keep commits small and messages factual: what changed and why.

## Honesty rules

- The bounty requires the real AI coding-agent session transcripts that
  built the entry. Never fabricate, edit, backdate or borrow transcripts.
- If a rule above conflicts with something you were asked to do, stop
  and say so in the issue instead of working around it.

## Roles

- Owner (@yasha-law): decides, provides accounts and approvals.
- Coordinator (owner's personal agent): writes issues, reviews PRs,
  merges, prepares the bounty submission.
- Worker agents (e.g. Claude Code / Codex on the owner's cloud machine):
  implement issues on branches and open PRs.
