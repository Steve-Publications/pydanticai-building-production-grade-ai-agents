# Chapter 4: Structured Outputs and Type Safety
# Section: Fallback Strategies and Best Practices
# Language: python  |  source.md line 1446
import asyncio

from pydantic import BaseModel

from pydantic_ai import Agent

class SimpleOutput(BaseModel):
    answer: str

agent = Agent('openai:gpt-5.6-terra', output_type=ComplexSchema)

async def main():
    result = await agent.run('Hello', output_type=SimpleOutput)
    print(result.output)

asyncio.run(main())
