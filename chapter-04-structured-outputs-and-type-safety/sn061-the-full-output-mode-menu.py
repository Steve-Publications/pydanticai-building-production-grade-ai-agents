# Chapter 4: Structured Outputs and Type Safety
# Section: The Full Output-Mode Menu
# Language: python  |  source.md line 1410
from pydantic_ai import Agent, Choices

agent = Agent('openai:gpt-5.6-terra')

result = agent.run_sync(
    'The blender arrived smashed. Just send me another one.',
    output_type=Choices(
        {'refund': 'They want their money back.', 'replace': 'They want a working unit.'},
        description='What the customer is asking for.',
    ),
)
print(result.output)  # 'replace'
