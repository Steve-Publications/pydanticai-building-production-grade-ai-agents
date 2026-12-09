# Chapter 4: Structured Outputs and Type Safety
# Section: Validation and Error Handling
# Language: python  |  source.md line 1186
from pydantic import BaseModel
from pydantic_ai import Agent, RunContext, ModelRetry

class Person(BaseModel):
    name: str
    age: int
    email: str

agent = Agent('openai:gpt-5.6-terra', output_type=Person)

@agent.output_validator
def validate_person(ctx: RunContext[object], data: Person) -> Person:
    if data.age < 0 or data.age > 150:
        raise ModelRetry(f'Invalid age: {data.age}')
    if not '@' in data.email:
        raise ModelRetry(f'Invalid email format: {data.email}')
    return data
