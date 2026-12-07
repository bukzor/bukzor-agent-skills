# When a trigger body outgrows its trigger

When a trigger's method is shared across triggers, or long enough to
deserve its own file, factor it out:

```
skill.kb/
├── must-read.kb/
│   ├── before/marking-kb-work-done.md   ─ "run the validation pass"
│   └── after/creating-or-editing-kb-files.md  ─ "run the quality passes"
├── quality-passes.kb/
│   ├── claudemd-enumeration.md
│   └── per-file-scope.md
└── procedures.kb/
    └── validation.md
```

Trigger file says **when**; procedure file says **how**. The trigger
references the procedure by path. Multiple triggers can reference one
procedure (deduplication).
