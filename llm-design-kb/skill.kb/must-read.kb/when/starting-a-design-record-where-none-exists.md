# When starting a design record where none exists

There is no `docs/dev/claims.kb/design.md` yet, so the record starts from this skill's skeleton.

The default home is `docs/dev/claims.kb/`, which leaves room for the
several ledgers a project accumulates. Bootstrap it by copying this
skill's `skeleton/` wholesale:

```bash
cp -r <this-skill>/skeleton/docs/dev/claims.kb <this-skill>/skeleton/docs/dev/claims.jsonschema.yaml docs/dev/
```

That lands `design.md` beside `design.kb/`, the six rung theories with
their questions and `why:` arrows, a `technical-policy.kb/` for
cross-cutting imperatives, and a bound schema for each collection. The
rungs arrive `standing: open` -- they are the questions, not answers,
and answering them is the first act. Each empty collection holds a
`.keepme` explaining itself; delete it when the first claim lands, and
delete any rung the project does not want.
