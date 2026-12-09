# Chapter 18: Advanced Multi-Agent Architecture Patterns
# Section: Step-by-Step Walkthrough: Building a Router
# Language: python  |  source.md line 7113
from pydantic_ai import Agent

router = Agent(
    'openai:gpt-5.6-luna',  # Fast, cheap model for routing
    output_type=RoutingDecision,
    instructions=(
        'Route customer requests to the appropriate specialist.\n\n'
        '- billing: Questions about invoices, payments, refunds, pricing\n'
        '- technical: Product issues, bugs, setup help, integrations\n'
        '- sales: New features, upgrades, recommendations\n'
        '- general: Everything else, greetings, small talk'
    ),
)
