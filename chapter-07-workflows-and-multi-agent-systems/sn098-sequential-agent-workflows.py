# Chapter 7: Workflows and Multi-Agent Systems
# Section: Sequential Agent Workflows
# Language: python  |  source.md line 2338
from pydantic_ai import Agent

researcher = Agent('anthropic:claude-sonnet-5', instructions='Research specialist')
summarizer = Agent('openai:gpt-5.6-terra', instructions='Summarization specialist')

async def research_and_summarize(topic: str):
    research_result = await researcher.run(f'Research: {topic}')
    summary_result = await summarizer.run(
        f'Summarize this research:\n{research_result.output}'
    )
    return summary_result.output
