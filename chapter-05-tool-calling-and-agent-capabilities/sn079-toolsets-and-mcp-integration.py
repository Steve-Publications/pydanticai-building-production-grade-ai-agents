# Chapter 5: Tool Calling and Agent Capabilities
# Section: Toolsets and MCP Integration
# Language: python  |  source.md line 1829
from fastmcp.client import Client
from fastmcp.client.transports import StdioTransport

from pydantic_ai import Agent
from pydantic_ai.mcp import MCPToolset

time_server = MCPToolset(
    Client(StdioTransport(command='python', args=['-m', 'mcp_server_time', '--local-timezone=America/New_York']))
)

agent = Agent(
    'openai:gpt-5.6-terra',
    toolsets=[time_server],
)
