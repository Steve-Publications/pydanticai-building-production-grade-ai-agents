# Chapter 7: Workflows and Multi-Agent Systems
# Section: Graph-Based Control Flow
# Language: python  |  source.md line 2542
from dataclasses import dataclass
from pydantic_ai import Agent
from pydantic_graph import GraphBuilder, StepContext, End

@dataclass
class ResearchState:
    """Shared state that persists across all steps in the graph."""
    research_summary: str = ''
    analysis_complete: bool = False

# Define the agents used in the workflow
researcher = Agent(
    'openai:gpt-5.6-terra',
    instructions='You are a research specialist. Provide detailed, well-structured findings.'
)
analyst = Agent(
    'anthropic:claude-sonnet-5',
    instructions='You are an analysis specialist. Critically analyze research findings and provide insights.'
)

# Create the graph with proper input and output types
g = GraphBuilder(
    state_type=ResearchState,  # Shared mutable state
    input_type=str,            # Graph receives a research topic as input
    output_type=str,           # Graph produces the final analysis as output
)

@g.step
async def research_step(ctx: StepContext[ResearchState, None, str]) -> str:
    """Step 1: Research the given topic.

    The StepContext generics are [StateT, DepsT, InputT]:
    - StateT: ResearchState (shared state)
    - DepsT: None (no dependencies injected)
    - InputT: str (the research topic from the graph input)
    """
    topic = ctx.inputs  # Access the initial graph input via ctx.inputs
    result = await researcher.run(f'Research the following topic thoroughly: {topic}')
    ctx.state.research_summary = result.output  # Store result in shared state
    return ctx.state.research_summary  # Pass research to next step

@g.step
async def analysis_step(ctx: StepContext[ResearchState, None, str]) -> str:
    """Step 2: Analyze the research findings.

    InputT is str because the previous step (research_step) returns str.
    """
    analysis_input = ctx.inputs  # The research summary from research_step
    ctx.state.analysis_complete = True
    result = await analyst.run(
        f'Analyze these research findings critically:\n\n{analysis_input}'
    )
    return result.output  # This becomes the graph output

# Define the edges that connect nodes
g.add(
    # Start node connects to the first step
    g.edge_from(g.start_node).to(research_step),
    # Research step connects to analysis step
    g.edge_from(research_step).to(analysis_step),
    # Analysis step connects to the end node
    g.edge_from(analysis_step).to(g.end_node),
)

# Build and run the graph
async def run_research_workflow():
    graph = g.build()
    result = await graph.run(
        state=ResearchState(),     # Initialize state
        inputs='The impact of quantum computing on cryptography',
    )
    print(f'Final output type: {type(result)}')  # str
    return result

import asyncio
asyncio.run(run_research_workflow())
