# Persist Sessions as individual local JSON files

Each **Session** is stored as its own git-ignored JSON file under `sessions/` (for example, `sessions/2026-12-20T23-30-00_<short-id>.json`), written atomically after every **Turn**. Each file records `session_id`, timestamps, `system_prompt`, `model`, and the full ordered list of **Turns**, while only a configurable sliding window of recent **Turns** is sent to the LLM to stay within the 8 GB RAM context budget.

Starting the **Chatbot** creates a new **Session** by default, with `--resume <id>` and `--last` available to continue an earlier one.

## Considered Options

- **In-memory only**: Simpler, but loses conversation history whenever the **Chatbot** exits.
- **SQLite database**: Better for complex querying across thousands of records, but opaque to inspect and adds unnecessary schema complexity for a learner-friendly local tool.

## Consequences

Learners can open, inspect, back up, or delete any **Session** with a plain text editor, and the **Chatbot** must handle atomic writes (write to a temp file, then replace) so interrupted runs never corrupt saved history.
