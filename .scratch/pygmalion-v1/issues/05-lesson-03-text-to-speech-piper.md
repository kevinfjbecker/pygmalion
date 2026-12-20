# 05: Lesson 03 — Text-to-speech with Piper

**What to build:** Deliver Phase 1 **Lesson** 03, teaching learners how offline text-to-speech works with Piper by converting typed text into spoken audio, with a runnable **Starter**, tested **Solution**, inline **Checkpoints**, and offline tests.

**Blocked by:** 01 (Repo hygiene and offline pytest harness), 02 (Shared model setup guide and directory layout)

**Status:** ready-for-agent

- [ ] **Lesson** guide explains TTS fundamentals, locating the shared Piper voice model, inline runnable **Checkpoints**, exercise, and manual verification test
- [ ] **Starter** runs cleanly without syntax errors
- [ ] **Solution** synthesizes text through an injectable TTS boundary, plays audio output, and passes offline `pytest` checks with a fake synthesizer
- [ ] Missing voice model path produces a clear, actionable error referencing the setup guide
