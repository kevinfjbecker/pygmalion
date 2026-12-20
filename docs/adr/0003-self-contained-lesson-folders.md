# Use self-contained Lesson folders with Starter, Solution, and tests

Each **Lesson** lives in its own directory under `tutorials/phase-*/NN-slug/` containing `README.md` (with inline runnable **Checkpoints**), a runnable `starter/`, a complete `solution/`, and `tests/`. Automated `pytest` checks verify every `solution/` against injected fakes/stubs so learners never receive broken tutorial code, while the final **Chatbot** package lives separately alongside the series in the same monorepo.

## Considered Options

- **Git branches or tags per Lesson**: Keeps the directory tree smaller, but forces beginners to wrestle with git checkout workflows and makes running or comparing two **Lessons** side by side awkward.
- **Tutorials only (no separate final app)**: Simplifies the repo slightly, but leaves the finished **Chatbot** tangled with tutorial scaffolding.
- **Separate code folders per Checkpoint**: Guarantees each intermediate step is stored verbatim, but duplicates code heavily and risks drift between copies.

## Consequences

There is deliberate code duplication across consecutive **Lessons**, which is acceptable because each **Lesson** stays self-contained, inspectable, and independently testable.
