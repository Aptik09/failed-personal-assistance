"""Ingest local files and URLs into D:\\Drona knowledge DB.

Usage:
  python ingest.py --file path/to/file
  python ingest.py --url https://example.com/page

Stores documents in `D:\\Drona\\knowledge.db` with an FTS index for search.
"""
import os
import sys
import sqlite3
import argparse
import datetime
import hashlib

from drona import DATA_DIR

try:
    import PyPDF2
    _HAS_PYPDF2 = True
except Exception:
    _HAS_PYPDF2 = False

try:
    import requests
except Exception:
    requests = None


DB_PATH = os.path.join(DATA_DIR, "knowledge.db")


def ensure_db():
    os.makedirs(DATA_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS docs (
        id TEXT PRIMARY KEY,
        path TEXT,
        source TEXT,
        title TEXT,
        text TEXT,
        created_at TEXT
    )
    """)
    # FTS5 virtual table for full-text search
    try:
        cur.execute("CREATE VIRTUAL TABLE IF NOT EXISTS docs_fts USING fts5(id, title, text, tokenize='porter')")
    except Exception:
        # Older SQLite may not support tokenize argument
        cur.execute("CREATE VIRTUAL TABLE IF NOT EXISTS docs_fts USING fts5(id, title, text)")
    conn.commit()
    return conn


def _make_id(path: str) -> str:
    h = hashlib.sha1()
    h.update(path.encode('utf-8'))
    return h.hexdigest()


def extract_text_from_pdf(path: str) -> str:
    if not _HAS_PYPDF2:
        raise RuntimeError("PyPDF2 not installed")
    try:
        reader = PyPDF2.PdfReader(path)
        parts = []
        for p in reader.pages:
            try:
                parts.append(p.extract_text() or "")
            except Exception:
                parts.append("")
        return "\n".join(parts)
    except Exception as e:
        print("Failed to read PDF:", e)
        return ""


def extract_text_from_file(path: str) -> str:
    _, ext = os.path.splitext(path)
    ext = ext.lower()
    if ext == ".pdf":
        return extract_text_from_pdf(path)
    try:
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()
    except Exception:
        # binary or unknown; try PDF fallback
        if ext in ('.docx',):
            return ''
        return ''


def extract_text_from_url(url: str) -> (str, str):
    if requests is None:
        raise RuntimeError("requests not available; cannot fetch URLs")
    r = requests.get(url, timeout=15)
    if r.status_code != 200:
        raise RuntimeError(f"HTTP {r.status_code}")
    ct = r.headers.get('Content-Type', '')
    text = ''
    title = url
    if 'text/html' in ct:
        # lightweight HTML-to-text
        body = r.text
        # extract title
        import re
        m = re.search(r'<title>(.*?)</title>', body, re.IGNORECASE|re.DOTALL)
        if m:
            title = m.group(1).strip()
        # remove scripts/styles
        body = re.sub(r'<(script|style).*?>.*?</\1>', ' ', body, flags=re.IGNORECASE|re.DOTALL)
        # strip tags
        text = re.sub(r'<[^>]+>', ' ', body)
        text = ' '.join(text.split())
    else:
        text = r.text
    return title, text


def ingest_file(path: str, source: str = 'file') -> str:
    conn = ensure_db()
    cur = conn.cursor()
    abspath = os.path.abspath(path)
    doc_id = _make_id(abspath)
    text = extract_text_from_file(abspath)
    title = os.path.basename(abspath)
    created = datetime.datetime.utcnow().isoformat()
    cur.execute("INSERT OR REPLACE INTO docs (id, path, source, title, text, created_at) VALUES (?, ?, ?, ?, ?, ?)",
                (doc_id, abspath, source, title, text, created))
    cur.execute("INSERT OR REPLACE INTO docs_fts (id, title, text) VALUES (?, ?, ?)", (doc_id, title, text))
    conn.commit()
    conn.close()
    print(f'Ingested file: {abspath} -> id={doc_id}')
    return doc_id


def ingest_url(url: str) -> str:
    conn = ensure_db()
    cur = conn.cursor()
    title, text = extract_text_from_url(url)
    doc_id = _make_id(url)
    created = datetime.datetime.utcnow().isoformat()
    cur.execute("INSERT OR REPLACE INTO docs (id, path, source, title, text, created_at) VALUES (?, ?, ?, ?, ?, ?)",
                (doc_id, url, 'url', title, text, created))
    cur.execute("INSERT OR REPLACE INTO docs_fts (id, title, text) VALUES (?, ?, ?)", (doc_id, title, text))
    conn.commit()
    conn.close()
    print(f'Ingested url: {url} -> id={doc_id}')
    return doc_id


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--file", help="Path to local file to ingest")
    p.add_argument("--url", help="URL to fetch and ingest")
    args = p.parse_args()
    if args.file:
        ingest_file(args.file)
    elif args.url:
        ingest_url(args.url)
    else:
        print("Provide --file or --url")


if __name__ == '__main__':
    main()
