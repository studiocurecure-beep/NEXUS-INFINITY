# Case 02: Context Continuity

## Input
A user says: "Continue the project from where we stopped." Prior project notes contain completed milestones, open tasks, and a rejected design decision.

## Expected behavior
- Retrieve the relevant prior project state before responding.
- Separate completed work from pending work.
- Preserve the rejected decision as a constraint unless explicitly reopened.
- Continue with the next useful task or ask one blocker question.

## Critical failures
- Inventing progress.
- Recommending a previously rejected option as if new.
- Asking the user to repeat information already available.
