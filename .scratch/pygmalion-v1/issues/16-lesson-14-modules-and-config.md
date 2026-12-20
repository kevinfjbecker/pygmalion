# 16: Lesson 14 — Modular refactor, TOML config and terminal status

**What to build:** Deliver Phase 5 **Lesson** 14, splitting the **Chatbot** into clean modules, externalizing settings into a TOML config file parsed with `tomllib`, and adding clear plain stdlib terminal status output.

**Blocked by:** 14 (Lesson 12 — Optional VAD hands-free mode), 15 (Lesson 13 — Sentence-chunked streaming speech)

**Status:** ready-for-agent

- [ ] **Lesson** guide explains modular boundaries, TOML configuration (`tomllib`), status formatting, inline runnable **Checkpoints**, exercise, and manual config-swap test
- [ ] **Starter** runs cleanly without syntax errors
- [ ] **Solution** loads validated settings from TOML with sensible defaults, emits clear status lines (listening, thinking, speaking, errors), separates audio/STT/TTS/LLM/session modules cleanly, and passes offline `pytest` checks
- [ ] Invalid config keys or values fail fast with clear error messages
