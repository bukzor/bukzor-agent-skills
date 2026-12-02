# yaml-language-server is not the expert (2026-11-22)

Found while wiring yaml-language-server 2.0.0 into nvim to follow
`skill://` references.

- It asks its client for any schema that is neither `file:` nor `http(s):`
  (`custom/schema/content`). Served from nvim, a `$ref: skill://...` inside
  a schema file resolves. This is its only extension point: there is no
  server-side plugin mechanism, so teaching it more means a fork or a proxy.
- A document's own modeline or `$schema` cannot name `skill://`: anything
  there that is not `file:` or `http` is resolved as a relative path
  (`resolveSchemaRef` in `yamlSchemaService.js`).
- It does not know the llmd dialect. `type: date` in
  `llm-claims-kb/jsonschema/claim.jsonschema.yaml` draws "Value is not
  accepted", because the file's modeline declares stock 2020-12.
- It parses YAML files only. Markdown frontmatter, the data these schemas
  govern, gets nothing.

So the client-serves-content arrangement works but fixes the least
important gap. The expert on these documents is the validator in this
package.
