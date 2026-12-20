# 11: Lesson 09 — First single-Turn push-to-talk Chatbot

**What to build:** Deliver Phase 3 **Lesson** 09, connecting microphone input, Vosk, `llama-server`, and Piper into a complete single-**Turn** push-to-talk voice **Chatbot**.

**Blocked by:** 08 (Lesson 06 — LLM memory and sliding-window context), 10 (Lesson 08 — Voice command loop)

**Status:** ready-for-agent

- [ ] **Lesson** guide explains the full push-to-talk **Turn** pipeline, inline runnable **Checkpoints**, exercise, and manual end-to-end spoken test
- [ ] **Starter** runs cleanly without syntax errors
- [ ] **Solution** executes Mic -> Vosk -> `llama-server` -> Piper for one **Turn** using injectable edge boundaries and passes offline `pytest` checks
- [ ] Empty transcription skips calling the LLM and reports status clearly
