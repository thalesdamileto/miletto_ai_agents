# miletto-ai-agents

Small experiments with [Agno](https://github.com/agno-agi/agno) agents in Python: tools, streaming, and session-scoped behavior. Longer-term agent ideas for data platforms live in [Projects.md](Projects.md).

## Requirements

- Python 3.12+
- [Ollama](https://ollama.com/) running locally, with the model you reference installed (for example `ollama pull llama3.1`)

## Setup

Create a virtual environment and install the libraries listed in [`pyproject.toml`](pyproject.toml) under `[project] dependencies` (version ranges there are the source of truth). For example with pip:

```bash
python -m venv .venv
.venv/Scripts/python -m pip install -U pip
.venv/Scripts/python -m pip install python-dotenv "agno>=2.6.5,<3" "ollama>=0.6.2,<0.7" "openai>=2.36,<3" "ddgs>=9.14.2,<10" "yfinance>=1.3,<2"
```

If you use Poetry, run `poetry install` from the repository root instead.

## Configuration

| File | Role |
|------|------|
| [settings.py](settings.py) | Loads `.env` from the repository root and defines shared values (for example `DEFAULT_MODEL`). |
| `.env` | Optional. Set `DEFAULT_MODEL` to the Ollama model id you use (for example `llama3.1`). |

Examples prepend the repo root to `sys.path` so `from settings import DEFAULT_MODEL` works when you run a script by path under `src/agno_examples/`.

## Examples (`src/agno_examples/`)

### `simple_agent.py`

Demonstrates:

- **Agent + Ollama + tools**: an agent using `Ollama` and `HackerNewsTools` to research a topic and answer in markdown.
- **Dev vs production-style streaming**: `development_call_method()` uses `agent.print_response(..., stream=True)` for quick CLI output. `production_call_method()` uses `agent.run(..., stream=True)` and a small **`ProductionStreamHandler`** that walks typed Agno events (`RunContentEvent`, tool events, `RunCompletedEvent`, `RunErrorEvent`) so you can plug in your own callbacks (SSE, logging, persistence).

Run from the repository root (adjust the interpreter path if needed):

```bash
.venv/Scripts/python src/agno_examples/simple_agent.py
```

### `callable_factories_agents.py`

Shows a **callable tools factory**: `tools` is a function `(run_context: RunContext) -> list[...]` instead of a fixed list. The example switches between `YFinanceTools` and `DuckDuckGoTools` based on `session_state["role"]` (`"finance"` vs default `"general"`). Two `print_response` calls illustrate different roles in one script.

Run:

```bash
.venv/Scripts/python src/agno_examples/callable_factories_agents.py
```

## Dependencies (high level)

Agno, the `ollama` Python client, `python-dotenv`, and tool-related libraries used by the examples (`ddgs`, `yfinance`, etc.) are listed in [pyproject.toml](pyproject.toml).
