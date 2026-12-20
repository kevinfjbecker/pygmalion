# 17: Lesson 15 — Final Lesson integration and offline error handling

**What to build:** Deliver Phase 5 **Lesson** 15, guiding learners through final integration, startup checks, graceful handling of missing models, unreachable `llama-server`, and missing audio devices, and complete offline verification.

**Blocked by:** 16 (Lesson 14 — Modular refactor, TOML config and terminal status)

**Status:** ready-for-agent

- [ ] **Lesson** guide provides a complete end-to-end offline checklist covering startup, multi-**Turn** chat, **Session** resume, and error scenarios
- [ ] **Starter** runs cleanly without syntax errors
- [ ] **Solution** fails gracefully with actionable messages for missing models, unreachable `llama-server`, malformed config, corrupt **Session** JSON, and missing audio devices
- [ ] Offline `pytest` suite verifies every failure mode and full end-to-end **Turn** flow without hardware or models
