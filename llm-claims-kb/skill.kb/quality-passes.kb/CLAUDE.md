# quality-passes.kb -- maintenance guide

One pass per file: a way a claims.kb rots, the scan that catches
it, and what a finding means. Passes a plain `.kb` also needs belong
to `Skill(llm-kb)`, and passes that judge the notation to
`Skill(llm-claims)` -- cite, don't copy, or the pass acquires two
versions that drift. A file here extending one of `Skill(llm-claims)`'s
holds only what the file form adds -- the scan, the fields -- and is
deleted once nothing does.
