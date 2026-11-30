# Agentic Ai Career Copilot

Tool-calling career assistant with SQLite conversation memory and a fictional six-job catalog. The local search is lexical, not semantic. The agent uses an OpenAI-compatible chat completion with two allowlisted tools. The session identifier is not authentication; do not expose publicly with real personal data.

Architecture: request → bounded LLM tool loop → job search / skill gap → response → SQLite memory.

Set `OPENAI_API_KEY` in your environment, then run `uvicorn app:app`. Use `/docs` to call `/chat` with a random session identifier (at least 16 characters) and message. `/jobs?q=python` works without an API key. Live LLM quality has not been evaluated.

## Setup and verification

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q
python -m evaluation.benchmark
```

Local results are in `results/`. These are small fixture/synthetic benchmarks, not production metrics. Docker: `docker build -t demo .` then `docker run --env-file .env -p 8000:8000 demo` (create `.env` first; mount a built index for product search). No public deployment is included.
