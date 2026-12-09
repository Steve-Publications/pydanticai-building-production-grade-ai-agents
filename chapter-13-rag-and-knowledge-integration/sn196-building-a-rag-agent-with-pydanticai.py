# Chapter 13: RAG and Knowledge Integration
# Section: Building a RAG Agent with PydanticAI
# Language: python  |  source.md line 5130
from dataclasses import dataclass
import asyncpg
from pydantic_ai import Agent, Embedder, RunContext

@dataclass
class RAGDeps:
    db_pool: asyncpg.Pool
    embedder: Embedder
    knowledge_base_name: str = 'company-docs'

# Create a RAG-enabled agent
rag_agent = Agent(
    'openai:gpt-5.6-terra',
    instructions='You are a helpful assistant with access to a knowledge base. Always cite your sources.',
    deps_type=RAGDeps,
)

@rag_agent.tool
async def search_knowledge_base(ctx: RunContext[RAGDeps], query: str) -> str:
    """Search the knowledge base for relevant information.

    Args:
        query: The search query describing what information you need
    """
    results = await search_chunks(ctx.deps.db_pool, ctx.deps.embedder, query, top_k=5)

    if not results:
        return f'No relevant information found in {ctx.deps.knowledge_base_name} for: {query}'

    # Format results for the model
    formatted_results = []
    for i, result in enumerate(results, 1):
        formatted_results.append(
            f'[Source {i}: {result["source"]}, Section: {result["section"]}]\n'
            f'{result["text"]}'
        )

    return '\n\n'.join(formatted_results)

# Run the agent
async def main():
    pool = await asyncpg.create_pool('postgresql://localhost/knowledge_base')
    embedder = Embedder('openai:text-embedding-3-small')
    deps = RAGDeps(db_pool=pool, embedder=embedder)

    try:
        result = await rag_agent.run('What is the return policy for online orders?', deps=deps)
        print(result.output)
    finally:
        await pool.close()

import asyncio
asyncio.run(main())
