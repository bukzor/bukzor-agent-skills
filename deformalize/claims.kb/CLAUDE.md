--- # workaround: anthropics/claude-code#13003
triggers:
    - when: reading a claim
      read: Skill(llm-claims)
    - when: writing, amending or judging a claim
      read:
          - Skill(llm-claims)
          - Skill(llm-claims-kb)
---

# claims.kb

Claim ledgers, one per subject. Where a new claim goes is each ledger's
own `CLAUDE.md` to say.
