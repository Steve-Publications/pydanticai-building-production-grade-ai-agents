# Chapter 4: Structured Outputs and Type Safety
# Section: Complex Nested Types and Enums
# Language: python  |  source.md line 1290
from enum import Enum

from pydantic import BaseModel
from pydantic_ai import Agent

class Priority(str, Enum):
    LOW = 'low'
    MEDIUM = 'medium'
    HIGH = 'high'
    CRITICAL = 'critical'

class Task(BaseModel):
    title: str
    priority: Priority
    assignee: str

agent = Agent('openai:gpt-5.6-terra', output_type=Task)
result = agent.run_sync('Create a critical task for John to fix the login bug')
task: Task = result.output
print(task.priority)  # Priority.CRITICAL
