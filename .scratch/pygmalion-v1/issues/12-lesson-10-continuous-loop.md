# 12: Lesson 10 — Continuous push-to-talk loop

**What to build:** Deliver Phase 4 **Lesson** 10, turning the single-**Turn** voice **Chatbot** into a continuous push-to-talk loop with multi-**Turn** memory, clean exit, and recoverable error handling.

**Blocked by:** 11 (Lesson 09 — First single-Turn push-to-talk Chatbot)

**Status:** ready-for-agent

- [ ] **Lesson** guide explains conversational loops, graceful `Ctrl+C`/quit handling, inline runnable **Checkpoints**, exercise, and manual multi-**Turn** test
- [ ] **Starter** runs cleanly without syntax errors
- [ ] **Solution** runs repeated push-to-talk **Turns**, preserves sliding-window context across **Turns**, recovers from a transient LLM error without losing the loop, and passes offline `pytest` checks
- [ ] Exiting cleanly prints a clear shutdown message without raw tracebacks
