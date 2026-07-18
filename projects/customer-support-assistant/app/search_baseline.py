"""A dependency-free search baseline for the teaching knowledge base."""

from __future__ import annotations

import argparse
import re
from dataclasses import dataclass
from pathlib import Path


KNOWLEDGE_DIR = Path(__file__).resolve().parents[1] / "data" / "knowledge-base"


@dataclass(frozen=True)
class SearchResult:
    path: Path
    score: float
    snippet: str


def normalize(text: str) -> str:
    return re.sub(r"\s+", "", text.lower())


def features(text: str) -> set[str]:
    """Use ASCII words plus Chinese character bi-grams as a simple baseline."""
    value = normalize(text)
    ascii_words = set(re.findall(r"[a-z0-9_-]+", value))
    chinese = "".join(re.findall(r"[\u4e00-\u9fff]", value))
    char_ngrams = {chinese[i : i + 2] for i in range(max(0, len(chinese) - 1))}
    if len(chinese) == 1:
        char_ngrams.add(chinese)
    return ascii_words | char_ngrams


def search(query: str, knowledge_dir: Path = KNOWLEDGE_DIR, limit: int = 3) -> list[SearchResult]:
    query_features = features(query)
    results: list[SearchResult] = []

    for path in sorted(knowledge_dir.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        document_features = features(path.stem + " " + text)
        overlap = query_features & document_features
        if not overlap:
            continue
        score = len(overlap) / max(1, len(query_features))
        snippet = " ".join(line.strip("# ") for line in text.splitlines() if line.strip())[:180]
        results.append(SearchResult(path=path, score=score, snippet=snippet))

    return sorted(results, key=lambda item: (-item.score, item.path.name))[:limit]


def main() -> int:
    parser = argparse.ArgumentParser(description="Search the teaching knowledge base")
    parser.add_argument("query", help="User question")
    parser.add_argument("--limit", type=int, default=3)
    args = parser.parse_args()

    results = search(args.query, limit=args.limit)
    if not results:
        print("没有找到相关文档。建议澄清问题或转人工客服。")
        return 1

    for index, result in enumerate(results, start=1):
        print(f"{index}. {result.path.name} | score={result.score:.2f}")
        print(f"   {result.snippet}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
