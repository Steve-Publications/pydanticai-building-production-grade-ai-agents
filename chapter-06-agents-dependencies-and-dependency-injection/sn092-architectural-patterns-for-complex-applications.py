# Chapter 6: Agents, Dependencies and Dependency Injection
# Section: Architectural Patterns for Complex Applications
# Language: python  |  source.md line 2190
from dataclasses import dataclass
from pydantic_ai import Agent

@dataclass
class ResearchDeps:
    source_api_key: str

@dataclass
class SummarizerDeps:
    max_words: int = 200

@dataclass
class OrchestratorDeps:
    task_queue_url: str

# research_agent.py
researcher = Agent(
    'anthropic:claude-sonnet-5',
    instructions='You are a research specialist.',
    deps_type=ResearchDeps,
)

# summarizer.py
summarizer = Agent(
    'openai:gpt-5.6-terra',
    instructions='You are a summarization specialist.',
    deps_type=SummarizerDeps,
)

# orchestrator.py
orchestrator = Agent(
    'openai:gpt-5.6-terra',
    instructions='You coordinate research and summarization tasks.',
    deps_type=OrchestratorDeps,
)
