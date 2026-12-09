# Chapter 14: Multimodal AI Agents
# Section: Image Generation
# Language: python  |  source.md line 5540
from pydantic_ai import ImageGenerator

generator = ImageGenerator('openai:gpt-image-2')
result = generator.generate_sync('A watercolor map of a floating city.')
image_bytes: bytes = result.image.data  # result.image is a BinaryImage
