# 04: Lesson 02 — Record voice to WAV

**What to build:** Deliver Phase 1 **Lesson** 02, teaching learners how to capture microphone audio at an appropriate sample rate, save it to a WAV file, and play it back, with a runnable **Starter**, tested **Solution**, inline **Checkpoints**, and offline tests.

**Blocked by:** 01 (Repo hygiene and offline pytest harness)

**Status:** ready-for-agent

- [ ] **Lesson** guide explains microphone capture, sample rates, saving WAV output, inline runnable **Checkpoints**, exercise, and manual playback check
- [ ] **Starter** runs cleanly without syntax errors
- [ ] **Solution** records via an injectable audio capture boundary, writes a valid WAV file, supports playback, and passes offline `pytest` checks with fake audio buffers
- [ ] Invalid durations or missing audio device errors produce clear, actionable messages
