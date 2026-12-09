# Chapter 8: Testing, Debugging and Observability
# Section: Testing PydanticAI Applications
# Language: python  |  source.md line 2909
from pydantic_ai import Agent
from pydantic_ai.messages import ModelResponse, TextPart
from pydantic_ai.models.function import AgentInfo, FunctionModel

def my_response(messages: list, info: AgentInfo):
    # Parse the user's message and return a controlled response
    if 'weather' in str(messages[-1]):
        return ModelResponse(
            parts=[TextPart(content='The weather in London is 15°C and cloudy.')]
        )
    return ModelResponse(parts=[TextPart(content='Hello!')])

agent = Agent('openai:gpt-5.6-terra')  # plain-text output

async def test_weather_extraction():
    m = FunctionModel(my_response)
    with agent.override(model=m):
        result = await agent.run('What is the weather in London?')
        assert '15°C' in result.output
