# 14: Lesson 12 — Optional VAD hands-free mode

**What to build:** Deliver Phase 4 **Lesson** 12, adding optional voice activity detection (VAD) so learners can speak hands-free while suppressing listening during audio playback to prevent self-echo loops.

**Blocked by:** 12 (Lesson 10 — Continuous push-to-talk loop)

**Status:** ready-for-agent

- [ ] **Lesson** guide explains speech start/end detection, silence timeouts, self-echo suppression, inline runnable **Checkpoints**, exercise, and manual hands-free test
- [ ] **Starter** runs cleanly without syntax errors
- [ ] **Solution** detects utterance start and end across injected audio frames, ignores input while speaking, keeps push-to-talk as the default, and passes offline `pytest` checks
- [ ] Background noise or brief pauses behave predictably without cutting off speech prematurely
