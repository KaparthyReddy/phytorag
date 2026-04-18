"""
retriever.py — Sparse + dense retrieval without PyTorch.

Uses TF-IDF (sklearn) with cosine similarity for fast, lightweight
semantic retrieval over the agronomic knowledge base.
No internet download required at runtime.

Two-stage pipeline:
  Stage 1 — TF-IDF cosine similarity over full corpus (broad pool)
  Stage 2 — Topic-diversity reranking (ensures varied results)
"""

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from .knowledge_base import get_all_texts, get_entry_by_id


class PhytoRetriever:
    def __init__(self, top_k: int = 4):
        self.top_k = top_k
        self._build_index()

    def _build_index(self):
        texts       = get_all_texts()
        self.ids    = [t[0] for t in texts]
        self.corpus = [t[1] for t in texts]

        print(f"  [PhytoRAG] Building TF-IDF index over "
              f"{len(self.corpus)} knowledge entries...", flush=True)

        self.vectorizer = TfidfVectorizer(
            ngram_range=(1, 2),      # unigrams + bigrams
            min_df=1,
            max_df=0.95,
            sublinear_tf=True,       # log(1+tf) — reduces impact of frequent terms
            strip_accents="unicode",
        )
        self.tfidf_matrix = self.vectorizer.fit_transform(self.corpus)
        print(f"  [PhytoRAG] Index ready — "
              f"{self.tfidf_matrix.shape[1]:,} features, "
              f"{self.tfidf_matrix.shape[0]} documents", flush=True)

    def retrieve(self, query: str, top_k: int = None) -> list[dict]:
        k     = top_k or self.top_k
        q_vec = self.vectorizer.transform([query])
        sims  = cosine_similarity(q_vec, self.tfidf_matrix).ravel()

        top_idx = np.argsort(sims)[::-1][:k]
        results = []
        for idx in top_idx:
            entry_id = self.ids[idx]
            entry    = get_entry_by_id(entry_id)
            results.append({
                "score":   float(sims[idx]),
                "entry":   entry,
                "snippet": self.corpus[idx][:300],
            })
        return results

    def retrieve_with_rerank(self, query: str,
                              pool_k: int = 12,
                              final_k: int = 4) -> list[dict]:
        """
        Broad retrieval then topic-diversity reranking.
        Ensures results span multiple agronomic topics.
        """
        pool = self.retrieve(query, top_k=pool_k)

        seen_topics = set()
        diverse     = []
        remainder   = []
        for r in pool:
            topic = r["entry"]["topic"]
            if topic not in seen_topics:
                seen_topics.add(topic)
                diverse.append(r)
            else:
                remainder.append(r)

        return (diverse + remainder)[:final_k]
