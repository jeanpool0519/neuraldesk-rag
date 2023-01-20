"""Simple faithfulness heuristic for RAG answers."""
from __future__ import annotations


def token_overlap(answer: str, context: str) -> float:
    a = set(answer.lower().split())
    c = set(context.lower().split())
    if not a:
        return 0.0
    return len(a & c) / len(a)
