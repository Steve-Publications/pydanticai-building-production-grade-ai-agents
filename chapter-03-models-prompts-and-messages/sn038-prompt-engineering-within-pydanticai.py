# Chapter 3: Models, Prompts and Messages
# Section: Prompt Engineering Within PydanticAI
# Language: python  |  source.md line 861
from pydantic import BaseModel
from pydantic_ai import Agent, RunContext, format_as_xml

class UserContext(BaseModel):
    name: str
    role: str

agent = Agent('openai:gpt-5.6-terra', deps_type=UserContext)

@agent.instructions
def system_instructions(ctx: RunContext[UserContext]) -> str:
    return f'''
    You are a data analyst. Here is the user's context:
    {format_as_xml(ctx.deps)}
    '''
