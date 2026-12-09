# Chapter 3: Models, Prompts and Messages
# Section: Streaming Responses and Real-Time Output
# Language: python  |  source.md line 975
import asyncio

from pydantic import BaseModel
from pydantic_ai import Agent

class MovieReview(BaseModel):
    title: str
    rating: int
    summary: str

agent = Agent('openai:gpt-5.6-terra', output_type=MovieReview)

async def main():
    async with agent.run_stream('Review Inception.') as response:
        # Structured outputs cannot use stream_text(); stream the partially
        # validated model as it arrives instead
        async for partial in response.stream_output():
            print(f'partial: {partial.title!r}', end='\r', flush=True)
        # After streaming completes, access the validated structured output
        review = await response.get_output()
        print(f'\n\nFinal: {review.title}: {review.rating}/10')

asyncio.run(main())
