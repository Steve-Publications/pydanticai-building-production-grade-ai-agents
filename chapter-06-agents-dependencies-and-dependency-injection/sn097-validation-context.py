# Chapter 6: Agents, Dependencies and Dependency Injection
# Section: Validation Context
# Language: python  |  source.md line 2293
from pydantic_ai import Agent, ModelRetry, RunContext

agent = Agent(
    'openai:gpt-5.6-terra',
    deps_type=AppDeps,
    validation_context={'environment': 'production', 'version': '2.1'},
)

@agent.output_validator
def production_validator(ctx: RunContext[object], data: str) -> str:
    if ctx.validation_context.get('environment') == 'production':
        # Stricter validation in production environments
        if not data.strip():
            raise ModelRetry('Empty response not allowed in production')
    return data
