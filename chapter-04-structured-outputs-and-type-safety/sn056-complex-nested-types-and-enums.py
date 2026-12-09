# Chapter 4: Structured Outputs and Type Safety
# Section: Complex Nested Types and Enums
# Language: python  |  source.md line 1250
from pydantic import BaseModel, Field
from typing import Optional, List

from pydantic_ai import Agent

class Address(BaseModel):
    street: str
    city: str
    postal_code: str

class ContactInfo(BaseModel):
    email: str
    phone: Optional[str] = None

class Employee(BaseModel):
    name: str = Field(description='Full name of the employee')
    age: int = Field(gt=0, description='Age in years')
    address: Address
    contact: ContactInfo
    skills: List[str]
    is_manager: bool = False

agent = Agent('openai:gpt-5.6-terra', output_type=Employee)
result = agent.run_sync('''
    Extract the details of Jane Smith, a 29-year-old senior developer
    who lives at 123 Main St, San Francisco, CA 94102. Her email is
    jane@company.com and phone is 555-0123. She knows Python, TypeScript,
    and Go and she manages a team of five engineers.
''')
employee: Employee = result.output
print(employee.name)         # Jane Smith
print(len(employee.skills))  # 3
print(employee.is_manager)   # True
