# Chapter 13: RAG and Knowledge Integration
# Section: Semantic Chunking
# Language: python  |  source.md line 4909
import tiktoken
from typing import List

def chunk_text_semantic(
    text: str,
    min_chunk_tokens: int = 150,
    max_chunk_tokens: int = 600,
    encoding_name: str = 'cl100k_base'
) -> List[str]:
    """Split text into chunks based on paragraph boundaries, respecting token limits.

    This splits on paragraph boundaries to keep coherent units together,
    but ensures chunks stay within token limits.

    Args:
        text: The input text to chunk
        min_chunk_tokens: Minimum tokens to attempt before starting a new chunk
        max_chunk_tokens: Maximum tokens per chunk
        encoding_name: Tiktoken encoding to use

    Returns:
        List of text chunks bounded by paragraph breaks.
    """
    encoding = tiktoken.get_encoding(encoding_name)
    paragraphs = [p.strip() for p in text.split('\n\n') if p.strip()]

    chunks = []
    current_chunk_parts = []
    current_token_count = 0

    for para in paragraphs:
        para_tokens = len(encoding.encode(para))

        # If this paragraph alone exceeds max, it becomes its own chunk
        if para_tokens > max_chunk_tokens:
            # Flush current chunk if any
            if current_chunk_parts:
                chunks.append('\n\n'.join(current_chunk_parts))
                current_chunk_parts = []
                current_token_count = 0
            # Add oversized paragraph as its own chunk
            chunks.append(para)
            continue

        # If adding this paragraph would exceed max, flush current chunk
        if current_token_count + para_tokens > max_chunk_tokens and current_chunk_parts:
            chunks.append('\n\n'.join(current_chunk_parts))
            current_chunk_parts = [para]
            current_token_count = para_tokens
        # If paragraph is large enough and we have content, consider new chunk
        elif para_tokens >= min_chunk_tokens and current_token_count > 0:
            chunks.append('\n\n'.join(current_chunk_parts))
            current_chunk_parts = [para]
            current_token_count = para_tokens
        else:
            current_chunk_parts.append(para)
            current_token_count += para_tokens

    # Flush remaining content
    if current_chunk_parts:
        chunks.append('\n\n'.join(current_chunk_parts))

    return chunks


# Example usage:
if __name__ == '__main__':
    sample_text = """
    First paragraph of a document. This introduces the main topic and
    sets the context for what follows.

    Second paragraph elaborates on the introduction. It provides additional
    details and examples to support the main argument.

    Third paragraph shifts to a related but distinct topic. The transition
    signals a change in focus.

    Fourth paragraph continues the second topic with more depth and analysis.

    Fifth paragraph concludes the document by summarizing key points.
    """

    chunks = chunk_text_semantic(sample_text)
    print(f'Created {len(chunks)} semantic chunks:')
    for i, chunk in enumerate(chunks, 1):
        tokens = tiktoken.get_encoding('cl100k_base').encode(chunk)
        print(f'Chunk {i}: {len(tokens)} tokens, {len(chunk.split(chr(10)))} lines')
