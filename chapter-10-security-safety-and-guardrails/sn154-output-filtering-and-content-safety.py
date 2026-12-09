# Chapter 10: Security, Safety and Guardrails
# Section: Output Filtering and Content Safety
# Language: python  |  source.md line 3737
from typing import Literal

from pydantic import BaseModel, Field

class SafeResponse(BaseModel):
    message: str = Field(max_length=500)
    action: Literal['answer', 'clarify', 'redirect']
    parameters: dict = {}
