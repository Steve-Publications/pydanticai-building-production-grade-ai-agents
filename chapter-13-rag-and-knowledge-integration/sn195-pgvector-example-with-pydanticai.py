# Chapter 13: RAG and Knowledge Integration
# Section: pgvector Example with PydanticAI
# Language: python  |  source.md line 5092
async def search_chunks(
    pool: asyncpg.Pool,
    embedder: Embedder,
    query: str,
    top_k: int = 5
) -> list[dict]:
    """Search for the most relevant chunks for a query."""
    # Embed the query
    query_result = await embedder.embed_query(query)
    query_embedding = query_result.embeddings[0]

    async with pool.acquire() as conn:
        # Find nearest neighbors using cosine similarity
        rows = await conn.fetch("""
            SELECT id, text, source_document, section_title,
                   1 - (embedding <=> $1::vector) AS similarity
            FROM chunks
            ORDER BY embedding <=> $1::vector
            LIMIT $2
        """, str(list(query_embedding)), top_k)

        return [
            {
                'id': row['id'],
                'text': row['text'],
                'source': row['source_document'],
                'section': row['section_title'],
                'similarity': float(row['similarity']),
            }
            for row in rows
        ]
