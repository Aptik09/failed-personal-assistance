"""Simple retrieval demo using the knowledge DB created by ingest.py

Usage:
  python retrieve.py "search terms"
"""
import os
import sys
import sqlite3
from drona import DATA_DIR

DB_PATH = os.path.join(DATA_DIR, "knowledge.db")


def search(query: str, top_k: int = 5):
    if not os.path.exists(DB_PATH):
        print("Knowledge DB not found. Run ingest.py first.")
        return []
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    # Use FTS5 match query
    try:
        cur.execute("SELECT id, title, snippet(docs_fts, 2, '...', '...', '...', 64) as snippet FROM docs_fts WHERE docs_fts MATCH ? LIMIT ?", (query, top_k))
        rows = cur.fetchall()
    except Exception:
        # Fallback simple LIKE search
        cur.execute("SELECT id, title, substr(text, 1, 200) FROM docs WHERE text LIKE ? LIMIT ?", (f"%{query}%", top_k))
        rows = cur.fetchall()
    conn.close()
    return rows


def main():
    if len(sys.argv) < 2:
        print("Usage: python retrieve.py 'search terms'")
        sys.exit(1)
    q = sys.argv[1]
    rows = search(q)
    if not rows:
        print('No results')
        return
    print(f'Found {len(rows)} results:')
    for r in rows:
        print('-', r)


if __name__ == '__main__':
    main()
