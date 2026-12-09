# Chapter 3: Models, Prompts and Messages
# Section: The Message Protocol: System, User and Assistant Messages
# Language: python  |  source.md line 747
@agent.instructions
def get_instructions(ctx: RunContext[DatabaseConn]) -> str:
    return f'You are a support agent for {ctx.deps.company_name}.'
