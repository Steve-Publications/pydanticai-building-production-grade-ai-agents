# Chapter 2: Foundations of PydanticAI
# Section: Built-in Capabilities
# Language: python  |  source.md line 448
from pydantic_ai import Agent
from pydantic_ai.capabilities import WebSearch

agent = Agent(
    'openai:gpt-5.6-terra',
    capabilities=[WebSearch(local='duckduckgo')],  # Uses DuckDuckGo as fallback
)
result = agent.run_sync('What is the latest news about quantum computing?')
print(result.output)
