# Chapter 8: Testing, Debugging and Observability
# Section: Mock Models and Deterministic Testing
# Language: python  |  source.md line 2997
from inline_snapshot import snapshot

async def test_full_response():
    result = await agent.run('Hello')
    assert result.output == snapshot('Hello! How can I help you?')
