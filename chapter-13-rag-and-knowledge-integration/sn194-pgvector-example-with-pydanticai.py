# Chapter 13: RAG and Knowledge Integration
# Section: pgvector Example with PydanticAI
# Language: python  |  source.md line 5059
import uuid

from pydantic_ai import Embedder

async def index_documents(
    pool: asyncpg.Pool,
    embedder: Embedder,
    documents: list[tuple[str, str, str]],  # (text, source, section_title)
    chunk_size: int = 500,
    overlap: int = 50
):
    """Chunk documents, embed them and store in the vector table."""
    async with pool.acquire() as conn:
        for text, source, section_title in documents:
            chunks = chunk_text_fixed(text, chunk_size, overlap)

            for i, chunk in enumerate(chunks):
                chunk_id = str(uuid.uuid4())

                # Generate embedding
                result = await embedder.embed_documents([chunk])
                embedding = result.embeddings[0]

                # Store in database (pgvector accepts the '[0.1, 0.2, ...]' text form)
                await conn.execute("""
                    INSERT INTO chunks (id, text, source_document, section_title, chunk_index, embedding)
                    VALUES ($1, $2, $3, $4, $5, $6)
                """, chunk_id, chunk, source, section_title, i, str(list(embedding)))
