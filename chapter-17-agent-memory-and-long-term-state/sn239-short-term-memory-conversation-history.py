# Chapter 17: Agent Memory and Long-Term State
# Section: Short-Term Memory: Conversation History
# Language: python  |  source.md line 6714
from pydantic_ai import Agent
from pydantic_ai.capabilities import ProcessHistory
from pydantic_ai.messages import ModelMessage

def truncate_history(messages: list[ModelMessage]) -> list[ModelMessage]:
    """Keep only the last 20 messages to stay within context limits."""
    if len(messages) > 20:
        return messages[-20:]
    return messages

agent = Agent(
    'openai:gpt-5.6-terra',
    capabilities=[
        ProcessHistory(truncate_history),
    ],
)
