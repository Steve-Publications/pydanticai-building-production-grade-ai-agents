# Chapter 11: Deployment, Monitoring and Production Patterns
# Section: Monitoring Dashboards and Metrics
# Language: python  |  source.md line 4060
import logfire

from pydantic_ai import Agent

agent = Agent('openai:gpt-5.6-terra')

result = agent.run_sync('Write a haiku about observability.')

logfire.info('Agent run completed',
    output_type=type(result.output).__name__,
    input_tokens=result.usage.input_tokens,
    output_tokens=result.usage.output_tokens,
)
