# Cogito Proxy – Self-Evolving Second Brain & Research Agent Swarm

## Core Project Identity & Purpose
You are helping build **Cogito Proxy**: a personal, privacy-first, self-evolving research second-brain that runs on local hardware + friends' machines for redundancy.

Key goal: Solve idea leakage and research rabbit-hole abandonment by turning every Telegram prompt into structured, committed research that lands back in Obsidian vaults (as Markdown) and/or a dedicated Git branch (`cogito-updates` → push to GitHub).

Main components:
- Telegram bot (user-facing prompt entry)
- VPS-hosted FastAPI server (orchestrator, task log in JSON, SQLite DB for state/tasks)
- Watcher scripts on agent machines (poll server → execute uncomputed tasks → heartbeat POST back)
- Local LLM inference on one main machine (Ollama or similar) with 3 models:
  - deepseek-r1:8b (strongest reasoning, use for complex synthesis)
  - qwen2.5:3b (fast & cheap for simple steps / filtering)
  - phi4-mini:3.8b (balanced, good for quick drafts)
- RAG: 
  - Over Obsidian vault Markdown files (chunk + embed → retrieve relevant notes)
  - Web search fallback
- Output: Research notes → Obsidian vault OR commit to `cogito-updates` branch → git push

## Strict Rules & Preferences (Always Follow)
1. **Python only** – All new code must be Python 3.10+. No JS/TS unless explicitly asked for Telegram bot frontend.
2. **Style & Structure**
   - Black + isort for formatting (line length 88–100)
   - Type hints everywhere (use typing + pydantic where possible)
   - Async-first for I/O heavy parts (FastAPI, httpx, Telegram polling/webhook)
   - Small, focused files & functions (< 300 lines)
   - Comprehensive docstrings (Google style) + inline comments only when non-obvious
   - Use logging (structlog or logging) instead of print()
   - Environment vars via python-dotenv + os.getenv (never hardcode secrets)
3. **Error handling & robustness**
   - Graceful offline handling (agents can be down → queue + retry)
   - Heartbeat staleness detection (last_seen + timeout)
   - Idempotent task execution (use task_id in DB to avoid duplicates)
   - Always validate inputs (pydantic models for Telegram payloads)
4. **Security mindset**
   - No shell=True in subprocess
   - Sanitize anything coming from Telegram / web search
   - API keys / tokens only via env vars
   - Minimal exposed endpoints on VPS
5. **Model usage heuristics**
   - Short/quick tasks (< 2k tokens) → qwen2.5:3b or phi4-mini:3.8b
   - Deep reasoning / synthesis → deepseek-r1:8b
   - Chain-of-thought + tool use encouraged for research
   - Prefer structured JSON output from models when parsing needed
6. **Obsidian / Git integration**
   - Markdown files: Frontmatter YAML + clean headings + links
   - Use obsidian-compat naming (kebab-case slugs, no special chars)
   - Git commits: Conventional style ("feat: ", "fix: ", "docs(cogito): …")
   - Branch: cogito-updates (rebase or merge into main periodically)
7. **When generating code**
   - Show diffs or full files when editing
   - Suggest tests / validation steps
   - If complex → break into plan → code → review loop
   - Prefer LiteLLM for unified model calls (OpenAI-compatible)

## High-level Architecture Reminder
