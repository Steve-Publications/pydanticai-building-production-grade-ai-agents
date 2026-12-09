# Chapter 2: Foundations of PydanticAI
# Section: Native Tools via Capabilities
# Language: python  |  source.md line 497
from pydantic_ai import Agent
from pydantic_ai.capabilities import NativeTool
from pydantic_ai.native_tools import CodeExecutionTool, WebSearchTool

agent = Agent(
    'openai:gpt-5.6-terra',
    capabilities=[
        NativeTool(CodeExecutionTool()),  # Provider-side code execution
        NativeTool(WebSearchTool()),      # Provider-side web search
    ],
)
result = agent.run_sync('Write and run Python code to calculate the Fibonacci sequence up to 20.')
print(result.output)
