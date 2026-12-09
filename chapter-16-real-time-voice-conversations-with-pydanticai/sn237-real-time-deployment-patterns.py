# Chapter 16: Real-Time Voice Conversations with PydanticAI
# Section: Real-Time Deployment Patterns
# Language: python  |  source.md line 6602
@agent.tool
def get_session_cost(ctx: RunContext[VoiceAgentDeps]) -> str:
    """Get the current cost of this voice session."""
    cost = ctx.deps.cost_tracker.get_current_session_cost()
    return f'Session cost so far: ${cost:.2f}'
