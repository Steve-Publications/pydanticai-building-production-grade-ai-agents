# Chapter 4: Structured Outputs and Type Safety
# Section: Complex Nested Types and Enums
# Language: python  |  source.md line 1317
from typing import Optional, Union

from pydantic import BaseModel
from pydantic_ai import Agent

class SimpleResponse(BaseModel):
    message: str

class ErrorResult(BaseModel):
    error_code: int
    message: str
    retry_after_seconds: Optional[int] = None

agent = Agent('openai:gpt-5.6-terra', output_type=Union[SimpleResponse, ErrorResult])
result = agent.run_sync('What is 2+2?')
output = result.output
if isinstance(output, SimpleResponse):
    print(f'Success: {output.message}')
elif isinstance(output, ErrorResult):
    print(f'Error: {output.error_code} - {output.message}')
