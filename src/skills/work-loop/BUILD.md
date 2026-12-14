# Build steps (code and make)

Read this when the mode is code or make, or when a session turns into building. The work loop's steps still run; this page adds a plan before its step 4, and the build rules and the proof table to its steps 4 and 5.

## Plan

- Done predicate: an observable check, such as the command that passes, the file with the right content, or the source that supports the claim. No check in mind means the task is still unclear.
- Checkable steps: each ends in a state you can verify, the riskiest unknown first, one thin path end to end before widening.
- Probe the weakest point first. For anything non-trivial, weigh one second approach and take the simplest that fully meets the request.
- Mark each step that deletes, overwrites, sends, publishes, pays, downloads or changes something shared: look at the target, then get the user's yes.
- When the request reads two ways, take the likelier reading and name it at the top of the report; ask only when the other reading would change the work.
- For a long or multi-part task, plan with `plan-any-task`.

Done when: the step list exists and every step has its check.

## Do

- One change, then its check. Debugging: one hypothesis, one change, one observation; a cause must explain every symptom, including why now. Build test-first where a test fits, and prove a new test can fail (`selftest-mutation-check`).
- Change surgically: every changed line traces to the request. Match the file's existing style; keep adjacent code, comments and formatting as they are; remove only the imports, variables and functions your own change left unused, and name other dead code in the report. Write only the code the request needs: each option, abstraction and error path has a real caller or a case that can happen.
- When facts contradict the plan, change the plan. The signals: a step failing a third time, a workaround you cannot explain, an error you did not predict. Retry once for a timeout or a locked file; otherwise read the whole error and test a guess about its cause. Two fixes on one premise have failed: question the premise (`replan-on-failure`).

Done when: every step's check has passed, observed.

## Prove

| Output | Proof |
|---|---|
| Code | Run it and the tests near the change. A fix fails before and passes after; a test that passes either way proves nothing. |
| A file | Read it back from disk: right path, right name, complete. |
| Visual work | Look at it rendered at the size the user will see. |
| Numbers | Recompute by a second route, by script; every figure matches its source. |
| A setting | Trigger the behaviour and watch it happen. |

The fix changes the thing under test; tests, inputs and error handling stay honest. Then one pass over the whole: match every requirement to its evidence (name, location, format included); read the output as a sceptical reviewer would; try the next input, the empty case and the error path; for a fix, say why it failed and why it works now; remove your scaffolding. When a change can break something elsewhere, search its callers and run their tests; when the stakes are high, get a reviewer that is not the author. Then report by the loop's step 5.

Done when: every requirement has its evidence.
