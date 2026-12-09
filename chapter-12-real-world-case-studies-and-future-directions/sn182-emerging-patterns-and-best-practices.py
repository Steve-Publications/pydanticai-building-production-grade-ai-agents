# Chapter 12: Real-World Case Studies and Future Directions
# Section: Emerging Patterns and Best Practices
# Language: python  |  source.md line 4606
from dataclasses import dataclass
from datetime import datetime

from pydantic_ai import Agent

@dataclass
class PromptVersion:
    system_prompt: str
    version: str
    created_at: datetime

current_prompt = PromptVersion(
    system_prompt='You are a support agent...',
    version='v2.3',
    created_at=datetime.now(),
)

agent = Agent('openai:gpt-5.6-terra', system_prompt=current_prompt.system_prompt)
