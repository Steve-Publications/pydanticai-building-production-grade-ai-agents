# Chapter 13: RAG and Knowledge Integration
# Section: Agentic RAG
# Language: python  |  source.md line 5251
# Recreate the agent so the iterative search tool can replace the basic one
# from the previous example (a tool name can only be registered once per agent).
rag_agent = Agent(
    'openai:gpt-5.6-terra',
    instructions='You are a helpful assistant with access to a knowledge base. Always cite your sources.',
    deps_type=RAGDeps,
)

@rag_agent.tool
async def search_knowledge_base(ctx: RunContext[RAGDeps], query: str) -> str:
    """Search the knowledge base. You can call this multiple times with different queries."""
    results = await search_chunks(ctx.deps.db_pool, ctx.deps.embedder, query, top_k=5)
    return format_search_results(results)

@rag_agent.tool
async def list_documents(ctx: RunContext[RAGDeps]) -> str:
    """List available documents in the knowledge base."""
    async with ctx.deps.db_pool.acquire() as conn:
        docs = await conn.fetch("SELECT DISTINCT source_document FROM chunks ORDER BY source_document")
        return '\n'.join(f'- {row["source_document"]}' for row in docs)
