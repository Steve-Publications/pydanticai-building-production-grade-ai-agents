# Chapter 10: Security, Safety and Guardrails
# Section: Input Validation and Sanitization
# Language: python  |  source.md line 3587
from typing import Optional

from pydantic import BaseModel
from pydantic_ai import Agent

class SensitiveData(BaseModel):
    name: str
    ssn: Optional[str] = None  # Will be caught if model returns SSN unexpectedly

agent = Agent('openai:gpt-5.6-terra', output_type=SensitiveData)
