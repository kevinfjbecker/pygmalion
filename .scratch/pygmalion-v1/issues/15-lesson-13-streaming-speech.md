# 15: Lesson 13 — Sentence-chunked streaming speech

**What to build:** Deliver Phase 4 **Lesson** 13, streaming LLM tokens over SSE from `llama-server`, buffering to sentence boundaries, and synthesizing/playing each sentence while the next is still generating.

**Blocked by:** 13 (Lesson 11 — Persistent JSON Sessions and resume)

**Status:** ready-for-agent

- [ ] **Lesson** guide explains SSE token streaming, sentence boundary buffering, perceived latency on CPU-only hardware, inline runnable **Checkpoints**, and manual latency test
- [ ] **Starter** runs cleanly without syntax errors
- [ ] **Solution** emits complete sentence chunks to TTS before the full LLM reply finishes, handles trailing fragments on stream end, persists the completed **Turn** once finished, and passes offline `pytest` checks with a stub streaming transport
- [ ] Mid-stream failure reports an actionable error without corrupting the saved **Session**
