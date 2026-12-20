# 18: Final app TOML config loader and validator

**What to build:** Add the final **Chatbot** package's TOML configuration loader, validator, and documented example config using Python 3.11+ stdlib `tomllib`.

**Blocked by:** 01 (Repo hygiene and offline pytest harness)

**Status:** ready-for-agent

- [ ] Example TOML config documents LLM server URL, model name, timeout, Vosk model path, Piper voice path, sample rate, max history **Turns**, **Sessions** directory, system prompt, and interaction mode (`push_to_talk` or `vad`)
- [ ] Config loader applies sensible defaults when optional values are omitted and supports loading an explicit config path
- [ ] Invalid interaction modes, negative/zero sample rates or history limits, or malformed TOML raise clear user-facing errors
- [ ] Unit tests verify default loading, explicit overrides, missing-file behavior, and validation failures
