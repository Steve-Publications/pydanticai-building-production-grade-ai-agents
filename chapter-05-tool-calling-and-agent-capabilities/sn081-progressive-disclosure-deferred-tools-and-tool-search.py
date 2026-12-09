# Chapter 5: Tool Calling and Agent Capabilities
# Section: Progressive Disclosure: Deferred Tools and Tool Search
# Language: python  |  source.md line 1881
from pydantic_ai import Agent, Tool
from pydantic_ai.capabilities import ToolSearch

# Mark rarely used tools as deferred:
def archive_audit_log(query: str) -> str:
    """Search the seven-year compliance archive."""
    ...

archive_tool = Tool(archive_audit_log, defer_loading=True)

# ToolSearch is auto-injected into every agent and costs nothing when no
# deferred tools exist; listing it documents the intent.
agent = Agent(
    'openai:gpt-5.6-terra',
    tools=[archive_tool],
    capabilities=[ToolSearch(max_results=10)],
)
