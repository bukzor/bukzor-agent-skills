--- # workaround: anthropics/claude-code#13003
triggers:
    - when: adding or changing an entry
      read: Skill(llm-subtask)
---

# Strategic Task Breakdowns

Detailed planning files for complex work. Create via `llm-subtask-todo --title "Title"`.
