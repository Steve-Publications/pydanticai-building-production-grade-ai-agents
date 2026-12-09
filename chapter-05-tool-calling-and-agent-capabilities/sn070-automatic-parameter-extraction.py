# Chapter 5: Tool Calling and Agent Capabilities
# Section: Automatic Parameter Extraction
# Language: python  |  source.md line 1656
from enum import StrEnum

from pydantic_ai import Agent, UseEnumMemberDocstrings

class Urgency(UseEnumMemberDocstrings, StrEnum):
    low = 'low'
    """Can wait a week."""
    high = 'high'
    """Needs attention today."""
