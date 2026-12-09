# Chapter 13: RAG and Knowledge Integration
# Section: Hybrid Search
# Language: python  |  source.md line 5192
async def hybrid_search(pool, embedder, query: str, top_k: int = 5) -> list[dict]:
    """Combine vector search with keyword matching using RRF."""
    # Vector search results
    vector_results = await search_chunks(pool, embedder, query, top_k=10)

    # Keyword search (BM25 via full-text index)
    async with pool.acquire() as conn:
        keyword_results = await conn.fetch("""
            SELECT id, text, source_document, section_title,
                   ts_rank(to_tsvector('english', text), plainto_tsquery('english', $1)) AS score
            FROM chunks
            WHERE to_tsvector('english', text) @@ plainto_tsquery('english', $1)
            ORDER BY score DESC
            LIMIT 10
        """, query)

    # Reciprocal Rank Fusion: combine results
    fused_scores = {}
    for rank, result in enumerate(vector_results):
        fused_scores[result['id']] = fused_scores.get(result['id'], 0) + 1 / (60 + rank)
    for rank, row in enumerate(keyword_results):
        fused_scores[row['id']] = fused_scores.get(row['id'], 0) + 1 / (60 + rank)

    # Return top-k by fused score
    sorted_results = sorted(fused_scores.items(), key=lambda x: x[1], reverse=True)[:top_k]
    return [{'id': rid, 'score': score} for rid, score in sorted_results]
