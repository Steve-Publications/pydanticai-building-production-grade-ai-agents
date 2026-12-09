# Chapter 10: Security, Safety and Guardrails
# Section: Input Validation and Sanitization
# Language: python  |  source.md line 3602
from pydantic_ai import Agent, ModelRetry, RunContext

agent = Agent('openai:gpt-5.6-terra')

@agent.output_validator
def validate_no_pii(ctx: RunContext[object], data: str) -> str:
    import re
    ssn_pattern = r'\d{3}-\d{2}-\d{4}'
    if re.search(ssn_pattern, data):
        raise ModelRetry('Output contains Social Security Numbers')
    return data
