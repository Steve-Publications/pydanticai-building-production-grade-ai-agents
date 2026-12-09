# Chapter 14: Multimodal AI Agents
# Section: Image Generation
# Language: python  |  source.md line 5520
from pydantic_ai import Agent
from pydantic_ai.capabilities import ImageGeneration

creative_agent = Agent(
    'anthropic:claude-sonnet-5',   # no native image generation
    capabilities=[ImageGeneration(fallback_image_model='openai:gpt-image-2')],
    instructions='When asked to create an image, generate it with your image tool.',
)

async def generate_image():
    result = await creative_agent.run('Generate an image of a futuristic city skyline at sunset.')
    print(result.output)
    # The image itself lives in the message history, not in result.output:
    # a local fallback returns it from the generate_image tool call
    # (ToolReturnPart.files); a native tool puts it in ModelResponse.images.
