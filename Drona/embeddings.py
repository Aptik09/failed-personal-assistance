"""Compute and store embeddings for documents in the knowledge DB.

Usage:
  python embeddings.py --build    # Compute embeddings and build FAISS index
  python embeddings.py --clear    # Clear embeddings and index
"""
import os
import sys
import sqlite3
import argparse
import json
import pickle
from drona import DATA_DIR

try:
    from sentence_transformers import SentenceTransformer
    _HAS_EMBEDDINGS = True
except Exception:
    _HAS_EMBEDDINGS = False

try:
    import faiss
    _HAS_FAISS = True
except Exception:
    _HAS_FAISS = False


KNOWLEDGE_DB = os.path.join(DATA_DIR, "knowledge.db")
EMBEDDINGS_DIR = os.path.join(DATA_DIR, "embeddings")
INDEX_PATH = os.path.join(EMBEDDINGS_DIR, "index.faiss")
META_PATH = os.path.join(EMBEDDINGS_DIR, "meta.json")


def ensure_embeddings_dir():
    os.makedirs(EMBEDDINGS_DIR, exist_ok=True)


def build_embeddings():
    if not _HAS_EMBEDDINGS or not _HAS_FAISS:
        print("sentence-transformers or faiss-cpu not installed. Install via: pip install sentence-transformers faiss-cpu")
        return
    
    ensure_embeddings_dir()
    
    # Load all docs from knowledge DB
    conn = sqlite3.connect(KNOWLEDGE_DB)
    cur = conn.cursor()
    cur.execute("SELECT id, title, text FROM docs")
    rows = cur.fetchall()
    conn.close()
    
    if not rows:
        print("No documents in knowledge DB. Ingest files first.")
        return
    
    print(f"Building embeddings for {len(rows)} documents...")
    
    # Load model
    model = SentenceTransformer('all-MiniLM-L6-v2')
    
    doc_ids = []
    texts = []
    for doc_id, title, text in rows:
        doc_ids.append(doc_id)
        # Combine title and text for embedding
        combined = f"{title}\n{text[:1000]}"  # Use first 1000 chars for speed
        texts.append(combined)
    
    # Compute embeddings
    embeddings = model.encode(texts, show_progress_bar=True)
    print(f"Computed {len(embeddings)} embeddings.")
    
    # Build FAISS index
    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(embeddings.astype('float32'))
    
    # Save index and metadata
    faiss.write_index(index, INDEX_PATH)
    with open(META_PATH, 'w') as f:
        json.dump({'doc_ids': doc_ids}, f)
    
    print(f"Saved FAISS index to {INDEX_PATH}")
    print(f"Saved metadata to {META_PATH}")


def search_by_embedding(query: str, top_k: int = 3):
    if not _HAS_EMBEDDINGS or not _HAS_FAISS:
        return []
    if not os.path.exists(INDEX_PATH):
        return []
    
    model = SentenceTransformer('all-MiniLM-L6-v2')
    query_emb = model.encode([query], show_progress_bar=False)
    
    index = faiss.read_index(INDEX_PATH)
    with open(META_PATH) as f:
        meta = json.load(f)
    doc_ids = meta['doc_ids']
    
    distances, indices = index.search(query_emb.astype('float32'), top_k)
    
    # Fetch full text from DB
    conn = sqlite3.connect(KNOWLEDGE_DB)
    cur = conn.cursor()
    results = []
    for idx in indices[0]:
        if 0 <= idx < len(doc_ids):
            doc_id = doc_ids[idx]
            cur.execute("SELECT title, text FROM docs WHERE id=?", (doc_id,))
            row = cur.fetchone()
            if row:
                results.append({'title': row[0], 'text': row[1][:500], 'doc_id': doc_id})
    conn.close()
    return results


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--build", action="store_true", help="Build embeddings and FAISS index")
    p.add_argument("--clear", action="store_true", help="Clear embeddings")
    args = p.parse_args()
    
    if args.build:
        build_embeddings()
    elif args.clear:
        if os.path.exists(INDEX_PATH):
            os.remove(INDEX_PATH)
        if os.path.exists(META_PATH):
            os.remove(META_PATH)
        print("Cleared embeddings.")
    else:
        print("Use --build or --clear")


if __name__ == '__main__':
    main()
