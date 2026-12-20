# 09: Lesson 07 — Live microphone stream to Vosk

**What to build:** Deliver Phase 3 **Lesson** 07, teaching learners how to stream live microphone audio directly into Vosk for real-time transcription without writing intermediate WAV files.

**Blocked by:** 04 (Lesson 02 — Record voice to WAV), 06 (Lesson 04 — Speech-to-text from WAV with Vosk)

**Status:** ready-for-agent

- [ ] **Lesson** guide explains streaming audio chunks, partial vs. final recognition results, inline runnable **Checkpoints**, exercise, and manual live-mic check
- [ ] **Starter** runs cleanly without syntax errors
- [ ] **Solution** feeds streamed audio chunks into an injectable recognizer boundary, outputs transcribed text, and passes offline `pytest` checks with fake streams
- [ ] Handles silent or empty audio cleanly without crashing
