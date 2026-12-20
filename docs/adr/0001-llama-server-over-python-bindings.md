# Use `llama-server` over HTTP instead of Python bindings

Pygmalion runs `llama.cpp` as a local `llama-server` process and talks to it from Python over HTTP using `requests` (OpenAI-compatible API). This keeps the learner setup free of C++ compiler toolchains and native wheel build failures on older Linux and Windows laptops, cleanly separates server lifecycle from the Python **Chatbot**, and makes token streaming straightforward.

## Considered Options

- **`llama-cpp-python` (in-process bindings)**: Avoids running a separate process, but building native wheels frequently fails for learners without matching compilers or BLAS libraries.
- **Ollama**: Easy to install, but adds a daemon layer that hides how `llama.cpp`, GGUF files, and quantization actually work.
- **`llama-cli` via `subprocess`**: Simple for a one-off prompt, but reloads the model per **Turn** and is awkward for multi-**Turn** streaming chat.

## Consequences

Learners start `llama-server` locally before running LLM **Lessons** or the **Chatbot**, and automated tests can stub the HTTP boundary cleanly without downloading a model.
