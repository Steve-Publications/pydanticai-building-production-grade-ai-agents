# Chapter 2: Foundations of PydanticAI
# Section: Built-in Capabilities
# Language: python  |  source.md line 476
from fastmcp.client import Client
from fastmcp.client.transports import StdioTransport

from pydantic_ai import Agent
from pydantic_ai.capabilities import MCP

filesystem_server = Client(
    StdioTransport(command='npx', args=['-y', '@modelcontextprotocol/server-filesystem', '/tmp'])
)
agent = Agent(
    'openai:gpt-5.6-terra',
    capabilities=[MCP(local=filesystem_server)],
)
# Agent can now use file system tools from the MCP server
