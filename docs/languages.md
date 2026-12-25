# Languages

<!-- agent-hint
covers: the shipped reply lines and the language selection
source: ovos_solver_failure_plugin/locale/, ovos_solver_failure_plugin/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: docs/persona.md, docs/python.md
-->

This page lists the languages that have reply lines, and tells how the engine selects one.

## Shipped lines

| Language | Lines | First line |
|---|---|---|
| pt-PT | not supported | |
| pt-BR | not supported | |
| es-CO | not supported | |
| fr-FR | 3 | Cerveau introuvable. |
| it-IT | not supported | |
| de-DE | not supported | |
| nl-NL | not supported | |
| da-DK | 3 | 404 hjerne ikke fundet |
| kab | 3 | 404 allaɣ ur yettwafa ara |
| hi-IN | not supported | |
| bn-IN | not supported | |
| mwr | not supported | |
| en-US | 3 | 404 brain not found |
| sv-SE | 3 | 404 hjärna hittades inte |

For a language that is not supported, the reply is `404`.

This command prints the shipped language folders:

```bash
ls ovos_solver_failure_plugin/locale
```

## How `lang` selects a folder

1. The engine looks for a folder in `locale/` whose tag matches `lang`. The case of the tag has no effect: `en-us` selects `en-US`.
2. Without such a folder, it takes the closest shipped language within the distance limit of `ovos-spec-tools`. For example, `en-GB` selects `en-US`.
3. The reply is `404` when the call has no `lang`, when no folder is close enough, or when the file has no line.

## The dialog file

Each folder holds one file, `no_brain.dialog`. Each line of the file is one reply. The engine picks a line at random. It skips blank lines and lines that start with `#`.

The engine uses each line as written. It does not expand `(a|b)` alternatives and it does not fill `{slot}` names.

Translate the lines with OVOS Localize.

---

[← Prev](persona.md) · [Home](index.md) · [Next →](python.md)
