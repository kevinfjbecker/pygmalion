# 20: Final app llama-server HTTP client and sentence chunker

**What to build:** Add the final **Chatbot** package's OpenAI-compatible `llama-server` HTTP client (single-shot and SSE streaming) and sentence-boundary chunker following ADR 0001.

**Blocked by:** 01 (Repo hygiene and offline pytest harness)

**Status:** ready-for-agent

- [ ] Sends OpenAI-compatible chat completion payloads with configurable server URL, model name, and timeout
- [ ] Supports both non-streaming replies and streaming SSE token iterators through an injectable HTTP transport
- [ ] Sentence chunker emits complete sentences on punctuation + whitespace boundaries and flushes any remaining fragment at stream end
- [ ] Connection failures, timeouts, and malformed SSE payloads raise clear, actionable errors; unit tests verify payloads, streaming, chunking, and error paths using a stub transport
