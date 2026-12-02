# Validator measurements and editor gaps (2026-11-22)

One file through `llm.kb-validate`, cold process: 0.19-0.26 s wall, nearly
all of it interpreter start and imports. Fast enough to run on every save.

What stands between the command line and an editor:

- Errors are formatted strings (`status: 'bogus' is not valid ...`). The
  instance path is folded into the text and there is no line number, so an
  editor can only pin every error to the top of the file.
- Input is a path read from disk; an unsaved buffer cannot be checked.
- Output is a human tree with status icons and a summary line; exit status
  2 means "errors found".
- Whether a `*.jsonschema.yaml` is itself checked against its dialect was
  not established.
