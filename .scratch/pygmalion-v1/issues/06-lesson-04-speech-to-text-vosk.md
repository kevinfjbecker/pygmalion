# 06: Lesson 04 — Speech-to-text from WAV with Vosk

**What to build:** Deliver Phase 1 **Lesson** 04, teaching learners how offline speech recognition works by transcribing a recorded WAV file with Vosk, with a runnable **Starter**, tested **Solution**, inline **Checkpoints**, and offline tests.

**Blocked by:** 01 (Repo hygiene and offline pytest harness), 02 (Shared model setup guide and directory layout)

**Status:** ready-for-agent

- [ ] **Lesson** guide explains offline STT fundamentals, loading the shared Vosk model, inline runnable **Checkpoints**, exercise, and manual verification test
- [ ] **Starter** runs cleanly without syntax errors
- [ ] **Solution** reads WAV audio and transcribes through an injectable recognizer boundary, passing offline `pytest` checks with a fake recognizer
- [ ] Missing Vosk model or unreadable WAV file yields a clear, actionable error message
