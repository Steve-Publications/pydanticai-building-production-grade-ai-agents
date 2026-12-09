# Chapter 13: RAG and Knowledge Integration
# Section: Fixed-Size Chunking
# Language: python  |  source.md line 4816
import tiktoken
from typing import List

def chunk_text_fixed(
    text: str,
    chunk_size: int = 500,
    overlap: int = 50,
    encoding_name: str = 'cl100k_base'
) -> List[str]:
    """Split text into fixed-size chunks with overlap using tiktoken.

    Args:
        text: The input text to chunk
        chunk_size: Maximum tokens per chunk (default: 500)
        overlap: Number of overlapping tokens between chunks (default: 50)
        encoding_name: Tiktoken encoding to use. 'cl100k_base' is used by
            gpt-3.5-turbo, gpt-4 and text-embedding-3 models.

    Returns:
        List of text chunks, each at most chunk_size tokens long.
    """
    # Get the tokenizer for the specified encoding
    encoding = tiktoken.get_encoding(encoding_name)

    # Encode the entire text into tokens
    tokens = encoding.encode(text)
    total_tokens = len(tokens)

    if total_tokens == 0:
        return []

    chunks = []
    start = 0

    while start < total_tokens:
        # Determine the end of the current chunk
        end = min(start + chunk_size, total_tokens)

        # Decode the tokens back to text for this chunk
        chunk_text = encoding.decode(tokens[start:end])
        chunks.append(chunk_text.strip())

        # Move start forward by (chunk_size - overlap) for the next chunk
        # This creates overlap between consecutive chunks
        start += chunk_size - overlap

    return chunks


# Example usage:
if __name__ == '__main__':
    sample_text = """
    Retrieval-Augmented Generation (RAG) is an architecture that lets a language
    model pull relevant external documents at query time and ground its answer
    in retrieved evidence. This reduces hallucination and gives models access
    to current or proprietary data without retraining.

    The RAG pipeline consists of four stages: chunking documents into
    manageable pieces, embedding each chunk into a vector representation,
    indexing vectors in a searchable database and retrieving relevant chunks
    at query time to provide as context to the model.

    Chunking quality directly impacts RAG performance. Poor chunking leads
    to retrieval of irrelevant context or fragmentation of coherent information.
    Good chunking preserves semantic meaning at chunk boundaries and respects
    the structure of the source document.
    """

    chunks = chunk_text_fixed(sample_text, chunk_size=100, overlap=20)
    print(f'Created {len(chunks)} chunks:')
    for i, chunk in enumerate(chunks, 1):
        tokens = tiktoken.get_encoding('cl100k_base').encode(chunk)
        print(f'Chunk {i}: {len(tokens)} tokens')
        print(f'  Preview: {chunk[:60]}...')
