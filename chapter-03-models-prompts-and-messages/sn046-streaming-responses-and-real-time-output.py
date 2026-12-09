# Chapter 3: Models, Prompts and Messages
# Section: Streaming Responses and Real-Time Output
# Language: python  |  source.md line 1029
from pydantic_ai import Agent

agent = Agent('openai:gpt-5.6-terra')

response = agent.run_stream_sync('Hello')
for chunk in response.stream_text():
    print(chunk, end='')
