import faiss
import numpy as np
from typing import List, Dict, Tuple
from sentence_transformers import SentenceTransformer

# ---------------------------------------------------
# 1. Load Sentence Transformer for Embeddings
# ---------------------------------------------------
embedding_model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
embedding_dim = 384  # Fixed for this model

# ---------------------------------------------------
# 2. Initialize FAISS Index
# Using L2 (Euclidean) distance for now
# You can switch to cosine similarity with IndexFlatIP + normalize embeddings
# ---------------------------------------------------
faiss_index = faiss.IndexFlatL2(embedding_dim)

# ---------------------------------------------------
# 3. Store associated content and metadata
# This will be used to fetch matched content
# ---------------------------------------------------
stored_texts: List[str] = []
metadata_store: List[Dict] = []

# ---------------------------------------------------
# 4. Add new content to FAISS
# ---------------------------------------------------
def add_to_faiss(texts: List[str], metadatas: List[Dict]) -> None:
    """
    Add text data and its metadata to FAISS index.

    Args:
        texts: List of content strings
        metadatas: Corresponding list of metadata dictionaries (platform, language, etc.)
    """
    embeddings = embedding_model.encode(texts)
    faiss_index.add(np.array(embeddings))
    stored_texts.extend(texts)
    metadata_store.extend(metadatas)


# ---------------------------------------------------
# 5. Semantic Search
# ---------------------------------------------------
def search_similar_content(query: str, top_k: int = 3) -> List[Tuple[str, Dict, float]]:
    """
    Find top_k most similar content pieces using FAISS.

    Returns:
        A list of tuples: (matched_text, metadata_dict, score)
    """
    query_vector = embedding_model.encode([query])
    D, I = faiss_index.search(np.array(query_vector), top_k)

    results = []
    for idx, score in zip(I[0], D[0]):
        if idx < len(stored_texts):
            result = (stored_texts[idx], metadata_store[idx], float(score))
            results.append(result)
    return results
