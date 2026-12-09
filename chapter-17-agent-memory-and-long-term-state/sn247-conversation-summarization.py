# Chapter 17: Agent Memory and Long-Term State
# Section: Conversation Summarization
# Language: python  |  source.md line 7010
from typing import List
from pydantic_ai import Agent
from pydantic_ai.messages import ModelMessage, ModelRequest, SystemPromptPart

summarizer = Agent(
    'openai:gpt-5.6-luna',
    instructions=(
        'Summarize this conversation, capturing:\n'
        '- Key decisions and conclusions\n'
        '- Important facts about the user\n'
        '- Action items and next steps\n'
        '- Any unresolved questions\n'
        'Keep it concise but complete. Do not include routine greetings.'
    ),
)

async def compress_history(messages: List[ModelMessage]) -> List[ModelMessage]:
    """Compress conversation history by summarizing older messages."""
    # Keep recent messages intact, summarize older ones
    recent_threshold = len(messages) - 20
    if recent_threshold <= 0:
        return messages

    older_messages = messages[:recent_threshold]
    recent_messages = messages[recent_threshold:]

    summary = await summarizer.run(str(older_messages))
    summary_message = ModelRequest(
        parts=[SystemPromptPart(content=f'Conversation summary:\n{summary.output}')]
    )

    return [summary_message] + recent_messages
