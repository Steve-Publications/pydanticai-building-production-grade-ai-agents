# Chapter 3: Models, Prompts and Messages
# Section: Prompt Engineering Within PydanticAI
# Language: python  |  source.md line 883
from pydantic import BaseModel
from pydantic_ai import Agent

class CustomerAction(BaseModel):
    action: str
    order_id: str | None = None
    size_request: bool | None = None

agent = Agent(
    'openai:gpt-5.6-terra',
    instructions=(
        'Extract the key information from customer inquiries.\n\n'
        'Example 1:\n'
        'Input: "I want to return my order #12345"\n'
        'Output: {"action": "return", "order_id": "12345"}\n\n'
        'Example 2:\n'
        'Input: "Can I exchange this for a different size?"\n'
        'Output: {"action": "exchange", "size_request": true}'
    ),
    output_type=CustomerAction,
)
