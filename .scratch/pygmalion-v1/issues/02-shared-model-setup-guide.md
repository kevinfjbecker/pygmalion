# 02: Shared model setup guide and directory layout

**What to build:** Document how learners download and place offline models once in a shared git-ignored model directory used across all **Lessons** and the final **Chatbot**, targeting CPU-only 8 GB RAM hardware.

**Blocked by:** 01 (Repo hygiene and offline pytest harness)

**Status:** ready-for-agent

- [x] Shared model subdirectories exist for speech-to-text (Vosk), language model (quantized GGUF for `llama-server`), and text-to-speech (Piper)
- [x] Setup documentation explains exact recommended lightweight models (~1.5B 4-bit quantized LLM, small Vosk model, lightweight Piper voice)
- [x] Instructions cover Linux as the primary reference OS with concise Windows setup callouts, including starting `llama-server` locally
- [x] Offline verification steps show how to confirm each model is present without an internet connection
