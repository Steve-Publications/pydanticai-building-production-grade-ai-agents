# Chapter 6: Agents, Dependencies and Dependency Injection
# Section: Dynamic Instructions and System Prompts
# Language: python  |  source.md line 2234
@agent.instructions
def dynamic_instructions(ctx: RunContext[AppDeps]) -> str | None:
    """Return additional instructions based on user preferences."""
    if ctx.deps.config.user_language == 'es':
        return 'Please respond in Spanish.'
    return None
