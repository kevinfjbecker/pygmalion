# 10: Lesson 08 — Voice command loop (Vosk + Piper)

**What to build:** Deliver Phase 3 **Lesson** 08, pairing Vosk and Piper into a simple spoken command-and-response loop (without an LLM) so learners verify two-way voice I/O before introducing LLM latency.

**Blocked by:** 05 (Lesson 03 — Text-to-speech with Piper), 09 (Lesson 07 — Live microphone stream to Vosk)

**Status:** ready-for-agent

- [ ] **Lesson** guide explains connecting STT and TTS with simple command matching, inline runnable **Checkpoints**, exercise, and manual spoken test
- [ ] **Starter** runs cleanly without syntax errors
- [ ] **Solution** recognizes predefined spoken phrases, replies via an injectable TTS boundary, exits cleanly on a quit phrase, and passes offline `pytest` checks
- [ ] Unrecognized utterances receive a polite fallback response without crashing
