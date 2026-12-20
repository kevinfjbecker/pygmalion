# 07: Lesson 05 — First local LLM via llama-server

**What to build:** Deliver Phase 2 **Lesson** 05, teaching learners how to run a small quantized model via `llama-server` and send a prompt from Python over HTTP (`requests`), with a runnable **Starter**, tested **Solution**, inline **Checkpoints**, and offline tests.

**Blocked by:** 01 (Repo hygiene and offline pytest harness), 02 (Shared model setup guide and directory layout)

**Status:** ready-for-agent

- [ ] **Lesson** guide explains quantization, why Pygmalion uses `llama-server` over HTTP, inline runnable **Checkpoints**, exercise, and manual verification test
- [ ] **Starter** runs cleanly without syntax errors
- [ ] **Solution** sends OpenAI-compatible chat completion requests via an injectable HTTP transport and passes offline `pytest` checks with a stub transport
- [ ] Unreachable `llama-server` or HTTP timeout produces a clear, actionable error message
