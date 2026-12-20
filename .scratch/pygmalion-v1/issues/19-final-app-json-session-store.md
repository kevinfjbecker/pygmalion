# 19: Final app JSON Session store and context windowing

**What to build:** Add the final **Chatbot** package's local JSON **Session** store and sliding-window context builder following ADR 0002.

**Blocked by:** 01 (Repo hygiene and offline pytest harness)

**Status:** ready-for-agent

- [ ] Creates a new **Session** file named with a sortable UTC timestamp and short unique ID under the configured **Sessions** directory
- [ ] Persists `session_id`, `created_at`, `updated_at`, `system_prompt`, `model`, and ordered `turns` atomically (temp file in same directory, then replace) after every **Turn**
- [ ] Supports resuming an existing **Session** by ID or loading the most recent **Session** (`--last`)
- [ ] Context builder includes the system prompt plus only the most recent configured number of **Turns** while keeping full history intact on disk
- [ ] Missing or corrupt **Session** JSON raises clear, actionable errors; unit tests cover creation, atomic updates, resume, windowing, and corruption handling
