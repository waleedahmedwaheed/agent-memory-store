# Agent Memory Store

Long-term agent memory starter with short-term turns, summaries, and retrieval over past sessions.

Agents feel useful when they remember preferences, project context, and earlier decisions.

## Features

- Turn log
- Simple keyword recall
- Session summaries
- Hooks for vector search later

## Project layout

```text
src/
  memory.py      # in-memory store + demo
requirements.txt
```

## Quick start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python -m src.memory
```

## Memory layers

1. **Working memory** — current conversation  
2. **Episodic memory** — past sessions  
3. **Profile memory** — stable user preferences  

## Roadmap

- [ ] SQLite persistence
- [ ] Embedding-based recall
- [ ] Auto-summarization of old turns
- [ ] Privacy / delete-user-memory tools

## License

MIT
