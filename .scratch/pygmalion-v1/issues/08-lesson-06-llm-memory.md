# 08: Lesson 06 — LLM memory and sliding-window context

**What to build:** Deliver Phase 2 **Lesson** 06, teaching learners how system prompts, multi-**Turn** history, and bounded sliding-window trimming keep local LLM conversations coherent on 8 GB RAM hardware.

**Blocked by:** 07 (Lesson 05 — First local LLM via llama-server)

**Status:** ready-for-agent

- [ ] **Lesson** guide explains system prompts, user/assistant messages, context limits, inline runnable **Checkpoints**, exercise, and manual memory test
- [ ] **Starter** runs cleanly without syntax errors
- [ ] **Solution** preserves the system prompt, trims older **Turns** beyond a configurable limit, and passes offline `pytest` checks verifying exact message payloads sent to a stub LLM transport
- [ ] Handles edge cases (empty input, window size of 0 or 1, very long multi-**Turn** exchanges) cleanly
