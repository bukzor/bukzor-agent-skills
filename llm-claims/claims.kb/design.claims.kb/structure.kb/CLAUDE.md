# structure.kb -- maintenance guide

## What belongs here

A claim about the reasoning a ledger records, true of any notation for
it: what closes a claim, what a claim stands on, who may close what.

`explicit-form.kb/` is the one nested theory: a notation that writes the
structure out field by field. It imports the notation's words, which this
level does not.

## What does NOT belong here

A decision about the marks the shipped notation uses -> `../notation.kb/`.
A criterion for judging a notation -> `../good-smells.kb/`. A claim that
needs the word "sigil" is in the wrong theory.
