# 13: Lesson 11 — Persistent JSON Sessions and resume

**What to build:** Deliver Phase 4 **Lesson** 11, persisting each **Session** and all its **Turns** atomically to an individual local JSON file under `sessions/` with support for resuming prior **Sessions**.

**Blocked by:** 12 (Lesson 10 — Continuous push-to-talk loop)

**Status:** ready-for-agent

- [ ] **Lesson** guide explains the **Session** JSON schema, atomic write-and-replace safety, resume flags (`--resume <id>`, `--last`), inline runnable **Checkpoints**, and manual restart test
- [ ] **Starter** runs cleanly without syntax errors
- [ ] **Solution** creates a new **Session** by default, writes atomically after each **Turn**, resumes by ID or latest, keeps full history on disk while sending a bounded sliding window to the LLM, and passes offline `pytest` checks
- [ ] Corrupt or missing **Session** files produce clear, actionable errors
