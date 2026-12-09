# Chapter 4: Structured Outputs and Type Safety
# Section: NativeOutput: Leveraging Provider-Side Structured Outputs
# Language: python  |  source.md line 1368
from typing import List

from pydantic import BaseModel
from pydantic_ai import Agent, NativeOutput

class Person(BaseModel):
    name: str
    role: str

class MeetingInfo(BaseModel):
    title: str
    attendees: List[Person]
    date: str

agent = Agent(
    'openai:gpt-5.6-terra',
    output_type=NativeOutput(
        [MeetingInfo],
        name='MeetingInformation',
        description='Extracted meeting details from text.',
    ),
)
