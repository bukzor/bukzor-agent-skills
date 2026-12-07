# Before recording an idea

Read before capturing a speculative idea in `.claude/ideas.kb/`.

`.claude/ideas.kb/` captures unprioritized ideas without disrupting focused work.

**When to use:** Mid-task inspiration that deserves capture but not immediate pursuit.

**Lifecycle:**
1. **Exploring** — Initial capture, may be refined over time
2. **Promoted** → Becomes `todo.kb/` entry when ready for action
3. **Rejected** → Document reasoning (optionally as ADR), delete file
4. **Forgotten** — Acceptable; important ideas resurface naturally

**Key distinction:**
- `todo.kb/` = committed work, will be done
- `ideas.kb/` = speculative, might never happen

**Create ideas via:** `~/.claude/skills/llm-subtask/bin/llm-subtask-idea --title "Idea title"`
