# Pygmalion v1 Specification

## Problem Statement

Learners with basic Python familiarity who want to build a fully local, offline voice **Chatbot** face two hurdles:

1. **Fragmented, opaque tutorials.** Most guides either hide everything behind heavy frameworks and cloud APIs, require expensive GPUs, fail to install native C++ bindings on older laptops, or ship untested code snippets that break when readers try to follow along.
2. **Hardware and runtime constraints.** On older CPU-only machines (e.g., 8 GB RAM Linux laptops), running unquantized models, always-listening wake words, or waiting for a full LLM reply before speaking makes a local voice **Chatbot** sluggish or unusable.

## Solution

Pygmalion delivers two tightly aligned artifacts in a single repository:

1. **A 100% offline, CPU-only voice Chatbot** built on Python 3.11+, `sounddevice`/`soundfile`, Vosk (speech-to-text), `llama.cpp` via `llama-server` (local LLM over HTTP), and Piper (text-to-speech). It defaults to push-to-talk (with an optional VAD hands-free mode), streams spoken replies sentence by sentence so responses start quickly on modest CPUs, persists every **Session** as readable local JSON, and exposes clean terminal status output configured via TOML.
2. **A progressive 5-Phase, 15-Lesson tutorial series** where every **Lesson** takes 30–90 minutes, teaches one new concept, provides both a runnable **Starter** and a tested **Solution**, includes inline runnable **Checkpoints**, and is backed by automated tests so learners never receive broken tutorial code.

## User Stories

1. As a learner with basic Python familiarity, I want to follow a sequence of 30–90 minute **Lessons** grouped into **Phases**, so that I learn one audio or AI technology at a time without being overwhelmed.
2. As a learner, I want every **Lesson** to include a runnable **Starter**, so that I can begin coding from a clean, syntax-valid baseline.
3. As a learner, I want every **Lesson** to include a complete **Solution**, so that I can compare my work or recover if I get stuck.
4. As a learner, I want numbered **Checkpoints** inside each **Lesson** guide, so that I can run my code frequently and verify progress before moving on.
5. As a learner, I want every **Lesson**'s **Solution** to be verified by automated tests, so that I am never given broken tutorial code.
6. As a learner, I want to run a **Lesson**'s automated tests against my **Starter** as I work through the steps, so that I get clear feedback when I satisfy the **Lesson** deliverable.
7. As a learner on an older CPU-only laptop (8 GB RAM baseline), I want all models and libraries to run offline without a GPU or cloud API keys, so that I can use and test Pygmalion entirely locally.
8. As a learner on Linux (or Windows with setup notes), I want clear cross-platform Python installation steps and a single shared directory for downloaded models, so that I only download each model once across all **Lessons** and the final **Chatbot**.
9. As a learner, I want Python to talk to `llama.cpp` via `llama-server` over HTTP instead of compiled Python bindings, so that I avoid native C++ build failures and understand the client/server boundary.
10. As a learner in Phase 1, I want to play a WAV file from Python, so that I verify speaker output before adding AI.
11. As a learner in Phase 1, I want to record audio from my microphone to a WAV file and play it back, so that I verify microphone capture and sample rates.
12. As a learner in Phase 1, I want to synthesize text into spoken audio using Piper, so that I hear offline speech synthesis working independently.
13. As a learner in Phase 1, I want to transcribe a recorded WAV file offline using Vosk, so that I see offline speech recognition working independently.
14. As a learner in Phase 2, I want to start `llama-server` with a small quantized model (~1.5B 4-bit) and query it from Python over HTTP, so that I understand local LLM inference and quantization.
15. As a learner in Phase 2, I want to add a system prompt, multi-**Turn** history, and sliding-window trimming, so that I understand how conversation memory and context limits work.
16. As a learner in Phase 3, I want to stream live microphone audio directly into Vosk, so that I get real-time transcription without manually saving WAV files.
17. As a learner in Phase 3, I want to pair Vosk and Piper for a simple spoken command/response loop (without an LLM), so that I verify two-way voice I/O before introducing LLM latency.
18. As a learner in Phase 3, I want to connect microphone input, Vosk, `llama-server`, and Piper into a single push-to-talk **Turn**, so that I build my first working voice **Chatbot**.
19. As a learner in Phase 4, I want a continuous push-to-talk loop with clean exit and error recovery, so that I can hold a multi-**Turn** conversation without restarting the program.
20. As a learner in Phase 4, I want **Sessions** and their **Turns** persisted to local JSON files with resume support, so that conversations survive restarts and remain easy to inspect in a text editor.
21. As a learner in Phase 4, I want an optional voice activity detection (VAD) mode that detects speech start/end and suppresses listening while the **Chatbot** speaks, so that I can try hands-free conversation without echo loops.
22. As a learner in Phase 4, I want the **Chatbot** to stream LLM tokens, buffer them to sentence boundaries, and speak each sentence while the next is still generating, so that responses feel responsive on CPU-only hardware.
23. As a learner in Phase 5, I want the code split into clean modules with an external TOML configuration file and clear terminal status output, so that I can swap models, voices, or settings without editing source code.
24. As a learner in Phase 5, I want final package integration with clear errors for missing models, unreachable `llama-server`, or missing audio devices, so that I can troubleshoot offline operation easily.
25. As a **Chatbot** user, I want starting the **Chatbot** to create a new **Session** by default, so that I begin with a fresh context unless I ask to resume.
26. As a **Chatbot** user, I want to pass `--resume <id>` or `--last` when launching the **Chatbot**, so that I can continue an earlier **Session** with its saved history intact.
27. As a **Chatbot** user, I want every **Turn** saved atomically to the **Session**'s JSON file right after it completes, so that an unexpected exit or crash never corrupts my conversation history.
28. As a **Chatbot** user, I want the **Chatbot** to send only a configurable sliding window of recent **Turns** (plus the system prompt) to the LLM while keeping the full history on disk, so that long **Sessions** never blow out memory or context limits.
29. As a **Chatbot** user, I want clear plain-text terminal status updates (listening, thinking, speaking, transcribed input, generated reply, and actionable error messages), so that I always know what the **Chatbot** is doing without needing a heavy terminal UI framework.
30. As a **Chatbot** user, I want to configure the LLM endpoint URL, model name, Vosk model path, Piper voice path, audio sample rate, max history **Turns**, **Session** storage directory, system prompt, and interaction mode (push-to-talk vs. VAD) in a TOML file, so that tuning the **Chatbot** requires no code changes.
31. As a maintainer, I want a fast, deterministic, offline default test suite that requires no microphone, speakers, or downloaded models, so that every pull request and future session can verify all code reliably.
32. As a maintainer, I want an optional integration test suite marked separately for real hardware and local models, so that end-to-end verification can be run whenever a full local setup is available.

## Implementation Decisions

- **Canonical stack & runtime**: Python 3.11+ baseline, CPU-only 8 GB RAM target, cross-platform code with Linux as primary reference OS and Windows setup callouts. Dependencies are kept minimal: `sounddevice` and `soundfile` for audio, Vosk for offline speech-to-text, `requests` to call `llama-server` (OpenAI-compatible HTTP API), and Piper for offline text-to-speech. Standard library modules (`tomllib`, `json`, `tempfile`/atomic replace, plain stdout) handle configuration, **Session** persistence, and terminal status output.
- **Monorepo layout**: Progressive **Lessons** live under a tutorials tree organized by **Phase** (5 **Phases**, 15 **Lessons**). Each **Lesson** directory contains its guide with inline runnable **Checkpoints**, a runnable **Starter**, a complete **Solution**, and its automated tests. The finished **Chatbot** lives separately as an importable Python package with its own project metadata and test suite. A single git-ignored model directory at the repo root is shared across all **Lessons** and the final **Chatbot**; a separate git-ignored directory holds persisted **Session** JSON files.
- **15-Lesson roadmap across 5 Phases**:
  - Phase 1 (Individual Technologies): (1) play WAV audio, (2) record voice to WAV and play back, (3) text-to-speech with Piper, (4) speech-to-text from WAV with Vosk.
  - Phase 2 (Local AI): (5) run `llama-server` locally and query from Python, (6) system prompts, multi-**Turn** history, and sliding-window trimming.
  - Phase 3 (Combining Components): (7) live microphone stream into Vosk, (8) Vosk + Piper spoken command loop without an LLM, (9) first single-**Turn** push-to-talk voice **Chatbot** (Mic → Vosk → `llama-server` → Piper).
  - Phase 4 (Natural Conversation): (10) continuous push-to-talk loop with clean exit/error recovery, (11) local JSON **Session** persistence and resume, (12) optional VAD hands-free mode with self-echo suppression, (13) sentence-chunked streaming LLM → TTS.
  - Phase 5 (Complete Application): (14) modular refactor, TOML config, and plain terminal status output, (15) final package integration, graceful missing-model/offline error handling, and end-to-end verification.
- **Client/server LLM boundary (ADR 0001)**: All LLM interactions go over HTTP to a local `llama-server` process using an OpenAI-compatible chat completions contract (supporting both single-shot and streaming SSE responses). Default recommended model is a ~1.5B 4-bit quantized GGUF.
- **JSON Session persistence (ADR 0002)**: One JSON file per **Session**, named with a sortable timestamp and short unique ID. Files are updated atomically (write temp file in the same directory, then replace) after each **Turn**. New **Session** is created on start by default; `--resume <id>` and `--last` continue an existing one. Schema shape:
  - `session_id` (string)
  - `created_at` / `updated_at` (ISO-8601 UTC strings)
  - `system_prompt` (string)
  - `model` (string)
  - `turns` (ordered list of `{ "timestamp": string, "user": string, "assistant": string }`)
- **Context windowing**: Persisted **Sessions** retain every **Turn** on disk. When constructing an LLM request, only the system prompt plus the most recent configurable number of **Turns** are included.
- **Streaming speech pipeline**: In streaming mode, the LLM response stream is buffered until sentence boundaries (punctuation + whitespace or stream completion), emitting complete sentence chunks to Piper so audio playback begins before full generation finishes. The **Turn** is persisted once the full reply completes.
- **Interaction modes**: Push-to-talk is the default in v1. VAD mode is opt-in via configuration, detects speech start/end, and pauses capture while audio playback is active so the **Chatbot** does not transcribe its own voice.
- **Configuration contract**: Loaded from a TOML file via `tomllib` with sensible defaults and clear validation errors. Covers `llama-server` URL, model name, timeout, Vosk model path, Piper voice path, sample rate, max history **Turns**, **Sessions** directory, system prompt, and interaction mode (`push_to_talk` or `vad`).
- **Self-contained Lesson structure (ADR 0003)**: Every **Lesson** owns its own runnable `starter/`, tested `solution/`, and `tests/`, with inline **Checkpoints** in its `README.md` that match the verified `solution/`. Deliberate duplication across consecutive **Lessons** is accepted to keep each **Lesson** independent and easy to run.
- **Error handling**: Missing model files, unreachable `llama-server`, malformed config, unreadable **Session** JSON, or unavailable audio devices produce clear, actionable error messages instead of raw tracebacks.

## Testing Decisions

- **Proposed testing seams (confirm before building)**:
  1. **External I/O edge seam for the Chatbot**: Inject four thin boundaries into the orchestrator — Audio I/O (record/play samples), Speech-to-Text (audio → text), Text-to-Speech (text → audio), and LLM Transport (messages → reply text or token stream). All orchestration logic, sliding-window trimming, sentence chunking, atomic JSON **Session** persistence/resume, TOML config loading/validation, and terminal status output execute for real against fakes/in-memory buffers and a stub HTTP transport/server.
  2. **Lesson verification seam**: Each **Lesson**'s `tests/` exercises its `solution/` (and can be pointed at `starter/` by the learner) through the same high-level runnable entrypoints and edge fakes.
  3. **Optional integration seam (`@pytest.mark.integration`)**: Separate tests that exercise real microphones/speakers, downloaded Vosk/Piper models, and a live `llama-server`, excluded from the default `pytest` run.
- **What makes a good test**: Test observable external behavior (returned text, saved JSON structure and atomicity, emitted sentence chunks, status output lines, raised user-facing errors, HTTP request payloads built for `llama-server`). Never assert on private helper calls or mock internal modules.
- **Modules under test**:
  - Final **Chatbot** package: config loader/validator, **Session** store (create/save/atomic replace/list/resume/corrupt-file handling), context window trimmer, sentence chunker, `llama-server` HTTP client (non-streaming + SSE streaming + errors), STT/TTS/audio adapter wrappers, and the end-to-end **Turn** / **Session** orchestrator.
  - All 15 **Lessons**: each **Lesson**'s `solution/` passes its `tests/` under the default offline `pytest` run; each `starter/` imports/runs cleanly without syntax errors.
- **Prior art**: This is a greenfield repository with no existing test suite yet; the first scaffolded **Lesson** and package setup will establish the `pytest` conventions referenced by later **Lessons**.

## Out of Scope

- Wake word / always-listening keyword activation (deferred past v1).
- Tool calling, shell command execution, or agentic actions (v1 is strictly a conversational **Chatbot**, not an assistant).
- Graphical user interface (GUI) or rich TUI framework (plain stdlib terminal output only).
- Cloud APIs, API keys, or remote telemetry/sync.
- Multi-user authentication, databases (SQLite/Postgres), or web servers.
- GPU-required models or quantization tooling (users download pre-quantized GGUF files).
- Automated model downloading with installer GUIs (documented manual download steps first; an optional small download helper script is fine later, not required for v1).
- Maintaining separate full code directories for every inline **Checkpoint** within a **Lesson**.

## Further Notes

- Related repository docs: [GLOSSARY.md](file:///C:/Users/Kevin/Documents/GitHub/pygmalion/GLOSSARY.md), [0001-llama-server-over-python-bindings.md](file:///C:/Users/Kevin/Documents/GitHub/pygmalion/docs/adr/0001-llama-server-over-python-bindings.md), [0002-json-session-persistence.md](file:///C:/Users/Kevin/Documents/GitHub/pygmalion/docs/adr/0002-json-session-persistence.md), [0003-self-contained-lesson-folders.md](file:///C:/Users/Kevin/Documents/GitHub/pygmalion/docs/adr/0003-self-contained-lesson-folders.md).
- Source idea notes: [the_idea_1of2.md](file:///C:/Users/Kevin/Documents/GitHub/pygmalion/notes/the_idea_1of2.md), [the_idea_2of2.md](file:///C:/Users/Kevin/Documents/GitHub/pygmalion/notes/the_idea_2of2.md).
- For learner ergonomics, **Lessons** include `requirements.txt` instructions for `venv`, while the final package uses `pyproject.toml` configured for `pytest`.
- Ensure `.gitignore` covers `models/`, `sessions/`, `config.toml`, and Python virtual environments before committing code.
