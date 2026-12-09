# Chapter 13: RAG and Knowledge Integration
# Section: pgvector Example with PydanticAI
# Language: python  |  source.md line 5024
import asyncpg
from pydantic import BaseModel

class ChunkModel(BaseModel):
    """A chunk of text with its embedding for vector search."""
    id: str
    text: str
    source_document: str  # Original document filename or URL
    section_title: str = ''
    chunk_index: int = 0

async def create_vector_table(pool: asyncpg.Pool):
    """Create a table for storing chunks with pgvector embeddings."""
    async with pool.acquire() as conn:
        await conn.execute("""
            CREATE EXTENSION IF NOT EXISTS vector;

            CREATE TABLE IF NOT EXISTS chunks (
                id TEXT PRIMARY KEY,
                text TEXT NOT NULL,
                source_document TEXT NOT NULL,
                section_title TEXT NOT NULL DEFAULT '',
                chunk_index INTEGER NOT NULL DEFAULT 0,
                embedding vector(1536) NOT NULL  -- text-embedding-3-small uses 1536 dimensions
            );

            -- Create an index for fast similarity search
            CREATE INDEX IF NOT EXISTS chunks_embedding_idx
                ON chunks USING hnsw (embedding vector_cosine_ops);
        """)
