# Chapter 9: Performance Optimization and Scaling
# Section: Cost Optimization Techniques
# Language: python  |  source.md line 3479
from pydantic_ai.models.fallback import FallbackModel
from pydantic_ai.models.openai import OpenAIChatModel

model = FallbackModel(
    OpenAIChatModel('gpt-5.6-terra'),
    OpenAIChatModel('gpt-5.6-luna'),  # Cheaper fallback
)
