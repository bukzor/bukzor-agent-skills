---
managed-by: Skill(llm-subtask)
status: not-started
---

# Split the repo by kind: `skills/` and `plugins/`

**Priority:** Medium; the first plugin (`model-policy`) is being written now.
**Complexity:** Mechanical moves, plus a sweep of live path references.
**Context:** 2026-12-10, session 11357623, in `~` (the model-policy work,
`~/.claude/todo.kb/2026-12-10-000-One-central-policy-for-which-model-agent-started-Claude-runs-on.md`).
Mods are Claude Code plugins, installed from a marketplace; this repo is to
become one.

## The owner's rulings

> [!@bukzor] 2026-12-10, 11357623
> I think the repo name would still be accurate according to what i want to
> convey via the name, but the readme will need amended.

> [!@bukzor] 2026-12-10, 11357623
> it makes things easier if we don't mix. then we don't need weird
> introspection when we want to know "what kind of thing is this" or "give me
> all x-type things". as such, do we push things down to a skills/ and a
> marketplace/ directory?

> [!@bukzor] 2026-12-10, 11357623 (on `bin/` being symlinked into
> `~/.claude/skills`)
> it should never have been there. obviously? it's due to preexisting mixing
> of types, what i'm trying to avoid.

> [!@bukzor] 2026-12-10, 11357623 (on `llm-triggers/design.kb/040-design.kb/claude-code-adapter.md`:
> a plugin is "the only single-install bundle for shims, verbs, and teaching
> together")
> instead of reversing, honor it. It means a skill for a plugin should live in
> that plugin. obviously?

## Proposed layout

> [!DRAFT] agent-authored 2026-12-10, vetoable

```
.claude-plugin/marketplace.json   # lists ./plugins/<name>
skills/<name>/                    # a standalone skill; symlinked into ~/.claude/skills
plugins/<name>/                   # .claude-plugin/plugin.json; its own skills/, hooks/
README.md, CLAUDE.md, pyproject.toml, uv.lock, docs/, design-next.kb/, typings/
```

- `plugins/`, not `marketplace/`: the directory holds plugins, and the
  marketplace is the one manifest listing them. The manifest at the repo root
  lets `claude plugin marketplace add` take the repo itself, clone or GitHub.
- A skill that belongs to a plugin lives in it, `plugins/<p>/skills/<s>/`, and
  is listed as `<p>:<s>`. Today that is `llm-triggers` (its adapter mod) and
  perhaps `llm-must-read-kb`, once the adapter exists. Where `<p>` is `<s>`,
  the bare name still resolves, so `Skill(llm-triggers)` needs no rename:
  probed on Claude Code 2.1.341, a plugin `xprobe` with a skill `xprobe` ran
  from `/xprobe` and from the Skill tool given `xprobe`.
- `bin/` leaves `~/.claude/skills`. Whether it stays at the root as the repo's
  own tooling or becomes a kind of its own is open.

## Implementation steps

- [ ] Rule on the layout above, and on `bin/`.
- [ ] Root `.claude-plugin/marketplace.json`; `plugins/model-policy/` as its
      first entry.
- [ ] `git mv` each skill under `skills/`; repoint the 31 symlinks in
      `~/.claude/skills`, and drop `bin`.
- [ ] uv workspace members `llm-kb`, `llm-claims-kb` to `skills/...`; `uv sync`
      (the console scripts resolve through the old paths).
- [ ] Sweep live references to `bukzor-agent-skills/<skill>` (603 files mention
      the repo path on 2026-12-10, most of them historical records, which keep
      the old path).
- [ ] README: the two kinds, and how to install from the marketplace.

## Notes

Distinct from `2026-12-04-000-Revise-the-fleet--push-down-fold-split.md`,
whose "push down" moves content within a skill; this moves whole skills by
kind.
