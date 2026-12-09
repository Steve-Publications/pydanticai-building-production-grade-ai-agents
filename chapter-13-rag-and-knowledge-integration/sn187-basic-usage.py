# Chapter 13: RAG and Knowledge Integration
# Section: Basic Usage
# Language: python  |  source.md line 4753
from pydantic_ai import Embedder

# Initialize the embedder
embedder = Embedder('openai:text-embedding-3-small')

# Embed single documents
async def main():
    result = await embedder.embed_documents(['Hello world', 'Goodbye world'])
    print(f'Embedding dimensions: {len(result.embeddings[0])}')
    print(f'First embedding (first 5 values): {result.embeddings[0][:5]}')

import asyncio
asyncio.run(main())
