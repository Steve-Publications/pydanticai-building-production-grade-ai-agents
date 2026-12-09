# Chapter 13: RAG and Knowledge Integration
# Section: Re-Ranking
# Language: python  |  source.md line 5225
def format_search_results(results: list[dict]) -> str:
    """Format retrieved chunks for the model."""
    return '\n\n'.join(
        f'[Source: {result["source"]}, Section: {result["section"]}]\n'
        f'{result["text"]}'
        for result in results
    )

@rag_agent.tool
async def search_and_rerank(ctx: RunContext[RAGDeps], query: str) -> str:
    """Search the knowledge base and return the most relevant results."""
    # Retrieve a larger set of candidates
    candidates = await search_chunks(ctx.deps.db_pool, ctx.deps.embedder, query, top_k=15)

    # In production, send candidates to a re-ranker API (e.g., Cohere rerank, Voyage rerank)
    # For now, rely on similarity scores
    ranked = sorted(candidates, key=lambda c: c['similarity'], reverse=True)[:5]

    return format_search_results(ranked)
