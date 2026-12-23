# ovos-solver-failure-plugin documentation

<!-- agent-hint
covers: the reading order of the pages and a minimal persona file
source: ovos_solver_failure_plugin/__init__.py, ovos_solver_failure_plugin/locale/, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: README.md
-->

Give a persona a last handler that always replies, so that it does not stay silent.

The plugin ships reply lines in 5 languages.

## Quickstart

Install the plugin as the [README](../README.md#install) shows. Then save this persona file as `~/.config/ovos_persona/nobrain.json` and restart OpenVoiceOS:

```json
{
  "name": "NoBrain",
  "handlers": ["ovos-solver-failure-plugin"]
}
```

This persona replies to each question with one line of the session language. For a language without lines, the reply is `404`.

## Pages

| Page | What you get there |
|---|---|
| [Use in a persona](persona.md) | The persona file, the handler order and the cases that reach this engine |
| [Languages](languages.md) | The shipped lines and how `lang` selects them |
| [Use from Python](python.md) | The class, its methods and its entry point |
