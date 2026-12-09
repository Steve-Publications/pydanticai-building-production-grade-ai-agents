# Chapter 8: Testing, Debugging and Observability
# Section: Tracing and Distributed Debugging
# Language: python  |  source.md line 3036
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.trace import set_tracer_provider

from pydantic_ai import Agent

set_tracer_provider(TracerProvider())  # route spans to any OTel-compatible backend
agent = Agent('openai:gpt-5.6-terra')
agent.instrument = True  # Enable OpenTelemetry instrumentation
