---
label: POLICY_PLUGIN_HOME
standing: user
authority:
  address: '11357623'
  about: >-
    the agent's proposal: the plugin is a top-level folder of
    bukzor-agent-skills, symlinked into ~/.claude/skills as a skills-directory
    plugin, named claude-code-model-policy
  words: >-
    agreed: claude-code-model-policy

    go ahead
---

# The policy plugin lives at `claude-code-model-policy/` in `bukzor-agent-skills`

The policy plugin is the folder
`~/repo/github.com/bukzor/bukzor-agent-skills/claude-code-model-policy/`,
symlinked into `~/.claude/skills/`, where Claude Code loads a folder holding
`.claude-plugin/plugin.json` as a skills-directory plugin in every session,
with no install step. It holds the policy mod (the `turn.step` hook of
`DESIGN`), and this ledger under `docs/dev/`.

> [!@bukzor] 11357623
>
> at that point i'm not sure the push-down repays itself. it sounds like we
> can "upgrade" skills to plugins as needed via additional files?

> [!@bukzor] 11357623
>
> agreed: claude-code-model-policy
>
> go ahead

The name is the family's: `claude-code-*` is harness-specific (as
`claude-code-archeology`, `claude-code-surgery`), `llm-*` is not.
