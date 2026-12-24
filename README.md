# ovos-solver-failure-plugin

<!-- agent-hint
covers: what the plugin does, install, the persona file that selects it, one Python example
source: ovos_solver_failure_plugin/__init__.py, ovos_solver_failure_plugin/locale/, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) plugin is a chat engine for personas. It answers no question: it replies with a fixed line that says there is no brain. Put it last in the handler list of a persona, so that the persona replies when the handlers before it give no answer.

The plugin registers `ovos-solver-failure-plugin` in the `opm.agents.chat` entry point group.

## Install

```bash
uv pip install --prerelease=allow "ovos-solver-failure-plugin>=1.0.0a1" "ovos-persona>=0.8.0a1"
```

The command allows prereleases because the chat engine class of this plugin is in prereleases only. `ovos-persona` loads chat engines from version 0.8.0a1.

Run the command in the environment that runs OpenVoiceOS, then restart OpenVoiceOS.

## Configuration

The plugin has no config keys. A persona file selects it. This example is the file `~/.config/ovos_persona/oldschool.json`:

```json
{
  "name": "OldSchoolBot",
  "handlers": ["ovos-chat-openai-plugin", "ovos-solver-failure-plugin"],
  "ovos-chat-openai-plugin": {"key": "sk-..."}
}
```

| Key in the persona file | Effect |
|---|---|
| `name` | The name of the persona |
| `handlers` | The plugins that the persona tries, in order. Put `ovos-solver-failure-plugin` last |
| `ovos-chat-openai-plugin` | The config of the first handler. `ovos-persona` installs that plugin |

[Use in a persona](docs/persona.md) shows how the persona walks the list.

The persona file is not sufficient for voice use. The default OpenVoiceOS pipeline does not have the persona pipeline. Do the `mycroft.conf` steps of the [Quickstart](docs/index.md#quickstart).

## Example

```python
from ovos_solver_failure_plugin import FailureChatEngine

engine = FailureChatEngine()
print(engine.get_response("what is the weather", lang="en-US"))
```

The script prints one of these lines, picked at random:

<!-- dialog: en-US -->
```text
404 brain not found
please install a brain before asking me questions
critical error, brain not available
```

Pass `lang` in each call. Without `lang`, the reply is `404`.

The plugin has lines for `fr-FR`, `da-DK`, `kab`, `en-US` and `sv-SE`. See [Languages](docs/languages.md).

## Documentation

| Page | What you get there |
|---|---|
| [Use in a persona](docs/persona.md) | The persona file, the handler order and the cases that reach this engine |
| [Languages](docs/languages.md) | The shipped lines and how `lang` selects them |
| [Use from Python](docs/python.md) | The class, its methods and its entry point |
| [OVOS technical manual: personas](https://openvoiceos.github.io/beta-technical-manual/personas/) | Personas and the persona pipeline in OpenVoiceOS |

## Related projects

- [ovos-persona](https://github.com/OpenVoiceOS/ovos-persona) runs the handlers of a persona, this engine included.

## License

The [LICENSE](LICENSE) file holds the Apache License 2.0. The package metadata in `pyproject.toml` declares MIT.
