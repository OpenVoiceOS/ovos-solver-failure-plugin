# ovos-solver-failure-plugin documentation

<!-- agent-hint
covers: the reading order of the pages, a minimal persona file and the pipeline setup
source: ovos_solver_failure_plugin/__init__.py, ovos_solver_failure_plugin/locale/, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: README.md
-->

End a persona with a handler that always returns a line. When the handlers before it give no answer, the persona says that it has no brain.

The plugin ships reply lines in 5 languages.

## Quickstart

Install the plugin as the [README](../README.md#install) shows. Then save this persona file as `~/.config/ovos_persona/nobrain.json`:

```json
{
  "name": "NoBrain",
  "handlers": ["ovos-solver-failure-plugin"]
}
```

In OpenVoiceOS, a persona replies only when the persona pipeline of `ovos-persona` sends it an utterance. The default pipeline does not have this pipeline. Change `mycroft.conf`:

1. Add the stage `ovos-persona-pipeline-plugin-low` to `intents.pipeline`, before `ovos-fallback-pipeline-plugin-low`. A `pipeline` list in your file replaces the default list. Write the complete list, not only this stage.
2. Under `intents.ovos-persona-pipeline-plugin`, set `handle_fallback` to `true`.
3. In the same section, set `default_persona` to `NoBrain`.

Restart OpenVoiceOS. The persona then replies to each utterance that no earlier stage of the pipeline handles. The reply is one line in the language of the request. For a language without lines, the reply is `404`.

The manual page [Persona Pipeline](https://openvoiceos.github.io/beta-technical-manual/persona-pipeline/) describes the other setups.

## Pages

| Page | What you get there |
|---|---|
| [Use in a persona](persona.md) | The persona file, the handler order and the cases that reach this engine |
| [Languages](languages.md) | The shipped lines and how `lang` selects them |
| [Use from Python](python.md) | The class, its methods and its entry point |
