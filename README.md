# ResearchCrew — developer notes

Quick developer-facing reference for maintainers and contributors.

Requirements
- Python 3.10 - 3.13

Dependency management
- This project is set up to work with `uv` (optional). Use your preferred environment manager (venv, pipx, poetry, etc.).

Configuration
- Agent and task configuration lives in `research_crew/config/agents.yaml` and `research_crew/config/tasks.yaml`.
- Implementation/custom logic belongs in `research_crew/crew.py` and `research_crew/tools/`.
- Runtime entrypoints are in `research_crew/main.py`.

Run (dev)
- From project root, instantiate `ResearchCrew` and call `kickoff` (or use the `main.py` helpers).

Notes for maintainers
- Keep `crew.py` focused on wiring agents/tasks. Avoid adding long-running or I/O heavy setup at import time.
- Update `research_crew/tools/custom_tool.py` when adding tools; follow the input schema pattern used there.
- Use the `config/*.yaml` templates for quick edits; keys like `{topic}` and `{current_year}` are interpolated at runtime.

Support links and user-facing docs are intentionally omitted from this developer README; refer to upstream crewAI docs if needed.
