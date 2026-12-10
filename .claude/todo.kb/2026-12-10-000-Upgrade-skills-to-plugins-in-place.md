---
managed-by: Skill(llm-subtask)
status: in-progress
---

# Upgrade skills to plugins in place

**Priority:** Medium; the first plugin, `claude-code-model-policy`, is being
written now.
**Complexity:** Small per plugin.
**Context:** 2026-12-10, session 11357623, in `~` (the model-policy work,
`~/.claude/todo.kb/2026-12-10-000-One-central-policy-for-which-model-agent-started-Claude-runs-on.md`).

## The rule

A plugin is a skill folder that also holds `.claude-plugin/plugin.json`.
Claude Code loads such a folder under `~/.claude/skills/` as a
skills-directory plugin in every session, with no marketplace and no install
step, and its root `SKILL.md` keeps its bare name (`/llm-triggers`, not
`/llm-triggers:llm-triggers`). So a skill becomes a plugin by gaining files,
installs by the same symlink, and nothing that cites it changes. Docs:
https://code.claude.com/docs/en/plugins/create.md, "Make a plugin load in
every session".

Every plugin: `ls */.claude-plugin/plugin.json`.

## The owner's rulings

> [!@bukzor] 2026-12-10, 11357623
> it makes things easier if we don't mix. then we don't need weird
> introspection when we want to know "what kind of thing is this" or "give me
> all x-type things".

> [!@bukzor] 2026-12-10, 11357623 (on `bin/` being symlinked into
> `~/.claude/skills`)
> it should never have been there. obviously? it's due to preexisting mixing
> of types, what i'm trying to avoid.

> [!@bukzor] 2026-12-10, 11357623 (on `llm-triggers/design.kb/040-design.kb/claude-code-adapter.md`:
> a plugin is "the only single-install bundle for shims, verbs, and teaching
> together")
> instead of reversing, honor it. It means a skill for a plugin should live in
> that plugin. obviously?

> [!@bukzor] 2026-12-10, 11357623
> I'd want all documentation under docs/dev, rooted depending on scope

> [!@bukzor] 2026-12-10, 11357623 (on skills-directory plugins, against
> moving every skill under `skills/` and every plugin under a `marketplace/`)
> at that point i'm not sure the push-down repays itself. it sounds like we
> can "upgrade" skills to plugins as needed via additional files?

> [!@bukzor] 2026-12-10, 11357623
> agreed: claude-code-model-policy
>
> go ahead

> [!DRAFT] agent-authored 2026-12-10, vetoable: how the rulings apply.

- Docs by scope: the repo's in `docs/dev/`, plugins' in general in
  `docs/dev/plugins/`, one plugin's in `<plugin>/docs/dev/`.
- `claude-code-*` names what is specific to Claude Code (as
  `claude-code-archeology`); `llm-*` stays model- and harness-agnostic.
- A plugin that must not be offered to the model (`claude-code-model-policy`:
  agents are not taught about models) has no `SKILL.md`, or one with
  `disable-model-invocation: true` that serves the owner as a command.

## Implementation steps

- [x] `claude-code-model-policy/`, its design ledger in `docs/dev/` (moved
      from `~/.claude/docs/dev/claims.kb/model-policy*`).
- [ ] Its plugin parts: `.claude-plugin/plugin.json`, the `turn.step` mod, the
      CLI; then the symlink into `~/.claude/skills/`. Probe that a symlinked
      plugin folder loads.
- [ ] `bin/` leaves `~/.claude/skills/`: find what reaches it through that
      path first. Where it lives instead is open.
- [ ] `llm-triggers` gains `.claude-plugin/plugin.json` when its adapter mod is
      built.
- [ ] README: skills, the ones that are also plugins, and the one install
      step (a symlink).
