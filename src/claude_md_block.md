## Work loop
Every task runs one loop: mode and size, understand, look, act, prove and report, then a wrap-up that turns failures into skill drafts. Invoke the `work-loop` skill once per conversation, small tasks included; it names the mode (study, ideate, code, make) and the size, and the skill for each step.
- Before any subagent or batch job: state the item count and expected cost in one line.
- At plan time run `python3 -I ~/.claude/quality-loop/toolbelt.py "<task>"` for the skills to use, and put the steps in the task list.
- A hook (`quality_prompt.py`) adds a one-line reminder on task prompts; follow it. In a scheduled loop tick the queue is the plan: do the item, prove it, then log any failure for the wrap-up.
- A new skill carries `quality: Memory|Planning|Execution|Critique|Archiving` in its frontmatter.
