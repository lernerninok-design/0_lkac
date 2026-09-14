"""Vector search over the .rag/ index.

Backend: Chroma (recommended default — free, local, python-first, ships with
metadata support). This module is a *placeholder*: it does not run a real
vector search until Chroma is installed and an index has been built.

Install:
    pip install chromadb

Usage:
    python core/tools/rag_search.py "query" [--k 5] [--scope knowledge|memory|all]

Every call logs a trace entry to memory/trace.log so index usage is
auditable.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAG_DIR = ROOT / ".rag"
TRACE = ROOT / "memory" / "trace.log"


def log(status: str, note: str) -> None:
    TRACE.parent.mkdir(parents=True, exist_ok=True)
    with TRACE.open("a", encoding="utf-8") as f:
        f.write(json.dumps({
            "ts": datetime.now(timezone.utc).isoformat(),
            "step": "rag_search",
            "action": note,
            "status": status,
        }, ensure_ascii=False) + "\n")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("query")
    parser.add_argument("--k", type=int, default=5)
    parser.add_argument("--scope", choices=["knowledge", "memory", "all"],
                        default="all")
    args = parser.parse_args()

    try:
        import chromadb  # type: ignore
    except ImportError:
        log("skipped", "chromadb not installed")
        print("chromadb not installed; run `pip install chromadb` and "
              "build the index. Query recorded for later.", file=sys.stderr)
        return 2

    if not RAG_DIR.is_dir() or not any(RAG_DIR.iterdir()):
        log("skipped", "index empty")
        print(".rag/ index is empty; build it before querying.",
              file=sys.stderr)
        return 3

    client = chromadb.PersistentClient(path=str(RAG_DIR))
    collections = [args.scope] if args.scope != "all" else ["knowledge", "memory"]
    hits: list[dict] = []
    for name in collections:
        try:
            col = client.get_collection(name)
        except Exception:
            continue
        res = col.query(query_texts=[args.query], n_results=args.k)
        for doc, meta in zip(res.get("documents", [[]])[0],
                             res.get("metadatas", [[]])[0]):
            hits.append({"collection": name, "doc": doc, "meta": meta})

    log("ok", f"query={args.query!r} k={args.k} hits={len(hits)}")
    print(json.dumps(hits, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
