# Chapter 3: Models, Prompts and Messages
# Section: Supported LLM Providers and Model Selection
# Language: python  |  source.md line 718
from pydantic_ai import Agent
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.azure import AzureProvider

model = OpenAIChatModel(
    'gpt-5.6-terra',
    provider=AzureProvider(api_key='your-azure-token', azure_endpoint='https://your-endpoint.openai.azure.com', api_version='v2025-09-01'),
)
agent = Agent(model)
