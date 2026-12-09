# Chapter 9: Performance Optimization and Scaling
# Section: Cost Optimization Techniques
# Language: python  |  source.md line 3426
from pydantic_ai import Agent, format_as_xml
from pydantic_ai.messages import ModelMessage, ModelRequest, SystemPromptPart

async def summarize_history(messages: list[ModelMessage]) -> list[ModelMessage]:
    summarizer = Agent('openai:gpt-5.6-luna')
    summary = await summarizer.run(
        f'Summarize this conversation history:\n{format_as_xml(messages)}',
    )
    return [
        ModelRequest(parts=[SystemPromptPart(content=summary.output)])
    ]
