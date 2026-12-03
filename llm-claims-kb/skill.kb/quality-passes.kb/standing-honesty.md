# Standing Honesty

Extends `Skill(llm-claims)`'s [standing-honesty] with its scans over a
claims.kb, run from the ledger's root:

- bare with nothing to rest on -- `grep -rL -e '^verify:' -e '^why:'
  --include='*.md'` the files whose `standing: bare`, then read the
  survivors;
- the veto set -- `grep -rl 'standing: agent'`;
- the open set -- `grep -rl 'standing: open'`.

[standing-honesty]: ../../../llm-claims/skill.kb/quality-passes.kb/standing-honesty.md
