# Chapter 17: Agent Memory and Long-Term State
# Section: Step-by-Step Walkthrough: Semantic Memory with Hindsight
# Language: python  |  source.md line 6916
from pydantic_ai.embeddings import infer_embedding_model
import numpy as np
from typing import Dict, List

class SemanticMemoryStore:
    """A simple semantic memory store using vector embeddings."""

    def __init__(self):
        self.embedder = infer_embedding_model('openai:text-embedding-3-small')
        self.memories: Dict[str, Dict] = {}  # id -> {fact, embedding, category}

    async def add_memory(self, fact: str, category: str) -> str:
        """Embed and store a memory."""
        memory_id = f'mem-{len(self.memories) + 1}'
        embedding_result = await self.embedder.embed([fact], input_type='document')
        self.memories[memory_id] = {
            'fact': fact,
            'embedding': embedding_result.embeddings[0],
            'category': category,
        }
        return memory_id

    async def query(self, query: str, top_k: int = 5) -> List[str]:
        """Retrieve the most relevant memories for a query."""
        if not self.memories:
            return []

        query_result = await self.embedder.embed(query, input_type='query')
        query_embedding = np.array(query_result.embeddings[0])

        # Compute cosine similarity for all memories
        similarities = []
        for mem_id, mem in self.memories.items():
            mem_embedding = np.array(mem['embedding'])
            similarity = np.dot(query_embedding, mem_embedding) / (
                np.linalg.norm(query_embedding) * np.linalg.norm(mem_embedding)
            )
            similarities.append((mem_id, mem['fact'], similarity))

        # Return top-k most relevant facts
        similarities.sort(key=lambda x: x[2], reverse=True)
        return [fact for _, fact, _ in similarities[:top_k]]
