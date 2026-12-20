# 21: Final app audio, STT and TTS edge adapters

**What to build:** Add the thin, injectable edge adapters for audio capture/playback (`sounddevice`/`soundfile`), offline STT (Vosk), and offline TTS (Piper) in the final **Chatbot** package.

**Blocked by:** 01 (Repo hygiene and offline pytest harness)

**Status:** ready-for-agent

- [ ] Defines small, clean boundaries for Audio I/O (record/play), STT (audio -> text), and TTS (text -> audio)
- [ ] Real adapters validate model paths and audio availability upfront and raise clear, actionable errors instead of raw tracebacks
- [ ] Supports streaming audio capture cleanly for both push-to-talk and VAD modes
- [ ] Unit tests verify adapter behavior, input/output contracts, and error handling using fakes/in-memory buffers with zero hardware or downloaded models
