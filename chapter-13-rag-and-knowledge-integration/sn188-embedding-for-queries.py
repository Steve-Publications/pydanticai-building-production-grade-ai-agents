# Chapter 13: RAG and Knowledge Integration
# Section: Embedding for Queries
# Language: python  |  source.md line 4773
import asyncio

async def main():
    # Embed a query (optimized for search)
    query_embedding = await embedder.embed_query('What is the return policy?')
    print(f'Query embedding dimensions: {len(query_embedding.embeddings[0])}')

    # Compare with document embeddings
    # Documents with similar embeddings are semantically related

asyncio.run(main())
