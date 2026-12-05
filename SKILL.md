---
name: agent-handoff-workflow
description: Coordinate bounded implementation lanes with explicit path ownership, dependencies and evidence-based acceptance. Use for shared-repository handoffs or multi-agent work when delegation is authorized.
license: MIT
---

Establish the requested outcome, current checkout, existing changes and a finite stopping condition. Preserve unrelated edits. Delegation must already be allowed by the user or host; otherwise work sequentially using the same handoff format.

Assign one owner to each literal path prefix and identify shared interfaces before parallel edits. Give each lane its scope, excluded paths, required inputs, acceptance checks and reporting destination. Use [templates/handoff.md](templates/handoff.md); omit fields that add no useful constraint.

Freeze shared interfaces only when consumers have enough detail to proceed. Changes to a contract require notifying affected lanes and rechecking dependent work. Run [check_board.py](check_board.py) against the board for structural conflicts; its success is not substantive acceptance.

Review actual diffs, test output and user-visible behavior. Separate implemented, tested, simulated and deployed outcomes. A report saying done is not sufficient evidence. Return a focused correction when acceptance fails and keep the original owner until an explicit handoff.

Integrate scoped changes without staging another lane's unfinished files. Stop at the requested milestone or blocker and report what remains. Do not create recurring automation, invent user approval, expand scope or publish artifacts merely because a lane suggests it.
