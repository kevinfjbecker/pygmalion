# 22: Final app Turn/Session orchestrator and CLI

**What to build:** Wire the final **Chatbot** package together with its CLI entrypoint, push-to-talk default, optional VAD hands-free mode with self-echo suppression, sentence-chunked streaming speech, JSON **Session** persistence/resume, and plain stdlib terminal status output.

**Blocked by:** 18 (Final app TOML config loader and validator), 19 (Final app JSON Session store and context windowing), 20 (Final app llama-server HTTP client and sentence chunker), 21 (Final app Audio, STT and TTS edge adapters)

**Status:** ready-for-agent

- [ ] Launching the CLI starts a new **Session** by default and supports `--config`, `--resume <id>`, and `--last`
- [ ] Defaults to push-to-talk; when configured for VAD, detects speech start/end and suppresses listening during playback
- [ ] Streams LLM tokens through the sentence chunker to TTS so speech starts before full generation completes, then persists the **Turn** atomically once finished
- [ ] Prints clear plain-text terminal status updates (listening, thinking, speaking, transcribed input, reply, actionable errors) and exits cleanly on quit or `Ctrl+C`
- [ ] End-to-end orchestrator tests run offline against injected edge fakes and verify full multi-**Turn** conversations, resume, streaming, VAD suppression, and error recovery
