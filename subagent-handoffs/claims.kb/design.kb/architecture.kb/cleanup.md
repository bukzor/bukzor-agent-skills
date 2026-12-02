---
label: CLEANUP
standing: user
why:
  - tense.md
  - ../goals.kb/review.md
authority:
  address: "8a5881f3"
  words: "agent should use judgement on whether to ask for, wait for user review, depending on context [...] agent-warranted closure is fine as long as agent has \"high enough\" confidence (default: a rough likelihood >=85%?, but adjusted for contexts -- security much higher, POC/prototype work lower)"
---

# Done handoff files live until their work is accepted

A done handoff file exists only until its work is accepted. Once the
plan's success criteria pass and its units are accepted, cleanup
records the plan's commit range in the plan and `git rm`s the plan's
handoff collection. Its record stays in git, where review can continue
after the close.

The coordinator accepts a unit when it keeps the unit's commits at
Receive. It may accept, and close, on its own warrant when its
confidence that the user would accept is high enough. The bar is
roughly an 85% likelihood by default, and the coordinator moves it
with the context: higher as a wrong acceptance gets costlier or harder
to undo, lower as it gets cheaper. Below the bar, or when the context
calls for the user's eye, it asks for the user's review and waits.

> [!@bukzor] 8a5881f3
>
> - CLEANUP: agent should use judgement on whether to ask for, wait
>   for user review, depending on context
> - Recieve: agreed
> - Close -- agent-warranted closure is fine as long as agent has
>   "high enough" confidence (default: a rough likelihood >=85%?, but
>   adjusted for contexts -- security much higher, POC/prototype work
>   lower)

> [!DRAFT] 8a5881f3, vetoable
>
> The close commit names who accepted: `(accepted: coordinator)` or
> `(reviewed: user)`. Then `git log --grep 'accepted: coordinator'` is
> the user's queue of work closed without their review.
