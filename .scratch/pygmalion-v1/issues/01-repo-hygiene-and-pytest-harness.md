# 01: Repo hygiene and offline pytest harness

**What to build:** Set up the repository baseline so every **Lesson** and the final **Chatbot** share clean ignore rules, Python 3.11+ tooling, learner dependency definitions, and a working offline `pytest` runner.

**Blocked by:** None (can start immediately)

**Status:** ready-for-agent

- [x] `.gitignore` excludes downloaded model files, persisted **Session** JSON files, local TOML config, Python virtual environments, and cache artifacts
- [x] Project metadata configures `pytest` for Python 3.11+ with a registered `integration` marker excluded from the default test run
- [x] Learner requirements list the minimal core dependencies (`sounddevice`, `soundfile`, Vosk, `requests`, Piper, `pytest`) with no GPU or heavy UI frameworks
- [x] Running `pytest` in a fresh environment passes cleanly with zero hardware or downloaded models
