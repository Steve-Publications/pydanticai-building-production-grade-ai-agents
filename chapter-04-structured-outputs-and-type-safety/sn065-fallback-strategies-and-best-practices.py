# Chapter 4: Structured Outputs and Type Safety
# Section: Fallback Strategies and Best Practices
# Language: python  |  source.md line 1483
from pydantic import BaseModel
from pydantic_ai import Agent
from pydantic_ai.exceptions import UnexpectedModelBehavior

class Person(BaseModel):
    name: str
    age: int

agent = Agent('openai:gpt-5.6-terra', output_type=Person)
fallback_data = Person(name='unknown', age=0)

try:
    result = agent.run_sync('Extract data...')
    data: Person = result.output
except UnexpectedModelBehavior as e:
    # Structured output validation failed after all retries
    print(f'Could not extract valid data: {e}')
    data = fallback_data
