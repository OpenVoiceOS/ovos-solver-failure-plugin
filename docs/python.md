# Use from Python

<!-- agent-hint
covers: the FailureChatEngine class, its methods and its entry point
source: ovos_solver_failure_plugin/__init__.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/languages.md, docs/persona.md
-->

This page is for code that calls the engine without a persona.

## Call the engine

```python
from ovos_plugin_manager.templates.agents import AgentMessage, MessageRole
from ovos_solver_failure_plugin import FailureChatEngine

engine = FailureChatEngine()
messages = [AgentMessage(MessageRole.USER, "hello")]
reply = engine.continue_chat(messages, lang="en-US")
print(reply.content)
```

The script prints one of these lines, picked at random:

<!-- dialog: en-US -->
```text
404 brain not found
please install a brain before asking me questions
critical error, brain not available
```

## Class

`ovos_solver_failure_plugin.FailureChatEngine` is a subclass of `ChatEngine` from `ovos_plugin_manager.templates.agents`.

```text
FailureChatEngine(config=None)
continue_chat(messages, session_id="default", lang=None, units=None, tools=None)
```

`continue_chat` returns an `AgentMessage` with the role `ASSISTANT`. The content of `messages` has no effect on the reply. The engine reads no config key, and it ignores `session_id`, `units` and `tools`. It takes the language from the `lang` argument only.

The class gets these methods from `ChatEngine`:

| Method | Result |
|---|---|
| `get_response(utterance, session_id, lang, units)` | The reply as a string |
| `stream_sentences(messages, session_id, lang, units)` | The reply, split at line breaks |
| `stream_tokens(messages, session_id, lang, units)` | The reply, split at white space |

## Load by entry point

`ovos-plugin-manager` finds the class by the name `ovos-solver-failure-plugin`:

```python
from ovos_plugin_manager.agents import load_chat_plugin

engine = load_chat_plugin("ovos-solver-failure-plugin")()
print(engine.get_response("hello"))
```

This script prints `404`, because the call has no `lang`.

---

[← Prev](languages.md) · [Home](index.md)
