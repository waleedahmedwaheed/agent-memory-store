"""Agent memory store stub."""

from __future__ import annotations

class MemoryStore:
    def __init__(self) -> None:
        self.turns: list[str] = []

    def add(self, text: str) -> None:
        self.turns.append(text)

    def recall(self, query: str) -> list[str]:
        return [t for t in self.turns if query.lower() in t.lower()] or self.turns[-3:]

def main() -> None:
    store = MemoryStore()
    store.add("User prefers concise answers")
    store.add("Project is a RAG assistant")
    print("Recall:", store.recall("RAG"))

if __name__ == "__main__":
    main()
