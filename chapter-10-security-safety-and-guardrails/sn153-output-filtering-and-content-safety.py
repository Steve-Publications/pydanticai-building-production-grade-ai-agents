# Chapter 10: Security, Safety and Guardrails
# Section: Output Filtering and Content Safety
# Language: python  |  source.md line 3708
from dataclasses import dataclass

from pydantic_ai import Agent
from pydantic_ai_shields import InputGuard

@dataclass
class ModerationResult:
    is_safe: bool = True

class ModerationAPI:
    async def check(self, text: str) -> ModerationResult:
        # Call your provider's moderation endpoint here
        return ModerationResult()

moderation_api = ModerationAPI()

async def check_toxicity(prompt: str) -> bool:
    result = await moderation_api.check(prompt)
    return result.is_safe

agent = Agent(
    'openai:gpt-5.6-terra',
    capabilities=[InputGuard(guard=check_toxicity)],
)
