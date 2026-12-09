# Chapter 6: Agents, Dependencies and Dependency Injection
# Section: Dynamic Instructions and System Prompts
# Language: python  |  source.md line 2247
from datetime import UTC, datetime

@agent.instructions(name='date', on_change='append')  # stable id + append keeps the cache prefix
def add_the_date() -> str:
    return f'The date is {datetime.now(UTC).date()}.'
