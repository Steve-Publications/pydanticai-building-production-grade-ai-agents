# Chapter 4: Structured Outputs and Type Safety
# Section: Fallback Strategies and Best Practices
# Language: python  |  source.md line 1433
from pydantic import BaseModel
from pydantic_ai import Agent

class ComplexSchema(BaseModel):
    query: str
    filters: dict[str, list[str]]

agent = Agent('openai:gpt-5.6-terra', output_type=ComplexSchema, retries=5)
