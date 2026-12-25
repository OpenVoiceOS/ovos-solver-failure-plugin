# Use in a persona

<!-- agent-hint
covers: how ovos-persona calls the engine as a handler
source: ovos_solver_failure_plugin/__init__.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/languages.md, docs/python.md
-->

This page shows how to put the engine at the end of a persona, and when the persona reaches it. The persona logic is in [ovos-persona](https://github.com/OpenVoiceOS/ovos-persona), version 0.8.0a1 or higher.

## Example

```json
{
  "name": "OldSchoolBot",
  "handlers": ["ovos-chat-openai-plugin", "ovos-solver-failure-plugin"],
  "ovos-chat-openai-plugin": {"key": "sk-..."}
}
```

Save the file in `~/.config/ovos_persona/` with a name that ends in `.json`. To read persona files from another folder, set `personas_path` under `intents.ovos-persona-pipeline-plugin` in `mycroft.conf`. Write the full path, because `~` does not expand ([ovos-persona#270](https://github.com/OpenVoiceOS/ovos-persona/issues/270)).

In OpenVoiceOS, a persona replies only when the persona pipeline sends it an utterance. The default pipeline does not have this pipeline. The [Quickstart](index.md#quickstart) shows one setup. The manual page [Persona Pipeline](https://openvoiceos.github.io/beta-technical-manual/persona-pipeline/) describes the other setups.

## How the persona reaches the engine

```mermaid
flowchart TD
    Q[Question] --> H[Handlers before the last one, in order]
    H -->|first answer| R[Reply]
    H -->|no answer or error| F[ovos-solver-failure-plugin]
    F -->|line from no_brain.dialog, or 404| R
```

1. The persona tries the plugins of `handlers` in the order of the list. The key `solvers` is an alias of `handlers`.
2. When a handler gives no answer or raises an error, the persona tries the next one, with the two exceptions below the list.
3. The first answer is the reply.
4. The engine always returns a text. A handler that is listed after it does not run.

In OpenVoiceOS, the persona pipeline streams the reply. Two cases do not reach the engine when a persona streams:

- A handler raises an error after a part of its reply. The reply stops there.
- A chat engine streams an empty text. The persona takes the empty text as the answer, and speaks its own error message ([ovos-persona#312](https://github.com/OpenVoiceOS/ovos-persona/issues/312)). A chat engine that keeps the `stream_sentences` method of `ChatEngine` does this when its reply is empty.

## What the engine receives

The persona passes the messages, the session ID, the language and the unit system. The engine reads only the language. The language is the language of the request, or the language of the session.

## A missing plugin

When `handlers` names a plugin that is not installed, the persona does not load. `ovos-persona` writes the error to its log.

---

[← Prev](index.md) · [Home](index.md) · [Next →](languages.md)
