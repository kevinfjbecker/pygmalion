# 23: Optional integration tests and root README

**What to build:** Add opt-in `@pytest.mark.integration` smoke checks for real local hardware/models and update the repository root README to guide learners cleanly through all 15 **Lessons** and the final **Chatbot**.

**Blocked by:** 17 (Lesson 15 — Final Lesson integration and offline error handling), 22 (Final app Turn/Session orchestrator and CLI)

**Status:** ready-for-agent

- [ ] Optional integration tests check real audio devices, Vosk model loading, Piper synthesis, and live `llama-server` connectivity when explicitly requested
- [ ] Default `pytest` run excludes integration tests and passes green offline across all 15 **Lessons** and the final **Chatbot** package
- [ ] Root README clearly introduces Pygmalion, links the model setup guide, lists all 5 **Phases** / 15 **Lessons**, and documents running the final **Chatbot** (including `--resume`, `--last`, and `config.toml`)
- [ ] Terminology across README and docs matches `GLOSSARY.md`
