# Multi-part builds

Read this when step 1 of the work loop picked a multi-part build. Fan-out costs real tokens and money: `bounded-delegation` requires a budget, a concurrency cap and a check per task before any worker starts; this file is how to run within them.

The orchestrator (the session model) writes the spec, splits tasks, sets budgets, judges results, integrates and commits. It writes feature code only as one-line integration fixes.

## Before the first dispatch

1. Plan with `plan-any-task`. For a new product, settle the design with the user first.
2. Write the plan to `PLAN.md` in the project and keep the run's trail in `decisions.tsv`, one row per round. `PLAN.md` holds the goal, the quality bar as a numbered checklist of checkable items, the task list, the worker model and effort, the concurrency cap (default 3), the retries per task (default 2), and the total token budget. State the budget to the user and get a yes before the first dispatch.
3. Preflight each worker type with a one-line smoke test (model id valid, any GPU free). Drop any that fail.
4. One brief per task: deliverable path, the files it may touch, the interfaces of neighbouring tasks pasted in (workers read only finished files), a 10-line report cap, a token budget, and its acceptance check (a command or a visual check). Workers save to disk early, so a limit hit loses nothing.

## The loop

1. Dispatch up to the cap. The completion notice wakes you; leave the workers to run.
2. Check, cheapest first. Mechanical: build, tests, lint, file exists, size cap; a fail goes straight back. Evidence: rerun the gate yourself; for UI, screenshot desktop, mobile and reduced motion; for data, diff every number against its source; read test diffs, where a weakened or deleted test is a fail. Judgement: read the diff, not the worker's summary.
3. Verdict per task. PASS once you have run the check yourself: commit only the judged files. RETRY: one specific defect written into the brief, same worker, or one model tier up with the user's agreement. ESCALATE: fix it inline, or the user decides.
4. Log the round in `decisions.tsv`. After a context clear, reread `PLAN.md`, `decisions.tsv` and your project notes, not the chat.
5. Keep going until a stop rule fires.

## Stop rules (any one)

- Every checklist item passes: integrate, run the full check once more, report.
- The budget is used: stop and report what passes and what does not.
- Two rounds with no new PASS: stop and ask. A brief gets at most two tries.
- A usage limit warning: stop dispatching and write the state to disk.
- A task needs credentials, payment, a download, publishing or deleting: ask first.

## Costs measured on the author's setup (yours will differ)

- A small-model subagent cost about 90k to 180k tokens whatever the task size (a 20-line edit cost 87k), because each one starts by loading its own context. Batch small fixes into one worker with a numbered list; do one-line fixes yourself.
- One mid-tier model run spent about 1M tokens. Move a task up a tier only after the smaller model fails it.
- Budget 130k to 150k per file-sized task, plus one review agent (report only, five named defect classes, 12-line cap, about 130k) and the fix round after it.
- Parallel workers stay out of each other's way when the spec fixes the shared contract first (ids, function names, file APIs) and every brief carries it.
- Fix workers get the file, the symptom, the cause and the exact change, and work from that alone, without the spec or the skills.
- Worktrees can vanish: give each worker its own build dir.
- Read worker output with `head`, `grep` and `wc -c` first, to keep the orchestrator's context lean.
