# Chapter 4: Structured Outputs and Type Safety
# Section: Pydantic Models as Response Schemas
# Language: python  |  source.md line 1099
from pydantic import BaseModel
from pydantic_ai import Agent

class Person(BaseModel):
    name: str
    age: int
    email: str

agent = Agent('openai:gpt-5.6-terra', output_type=Person)
result = agent.run_sync(
    'Extract information about John Doe, a 34-year-old software engineer '
    'with the email john@example.com'
)
person: Person = result.output
print(person.name)       # John Doe
print(person.age)        # 34
print(person.email)      # john@example.com
