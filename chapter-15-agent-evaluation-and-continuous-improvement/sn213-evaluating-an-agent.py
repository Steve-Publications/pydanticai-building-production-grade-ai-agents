# Chapter 15: Agent Evaluation and Continuous Improvement
# Section: Evaluating an Agent
# Language: python  |  source.md line 5785
import asyncio

from pydantic_ai import Agent
from pydantic_evals.evaluators import EqualsExpected

support_agent = Agent(
    'openai:gpt-5.6-terra',
    instructions=(
        'You are a customer support agent for Acme Corp. Answer questions '
        'based only on the information provided in your knowledge base.'
    ),
)

async def agent_task(question: str) -> str:
    """Run the agent on a single case input and return the output."""
    result = await support_agent.run(question)
    return result.output

# Score each case by comparing the output to the expected answer
support_dataset.add_evaluator(EqualsExpected())

# Run evaluation
async def main():
    report = await support_dataset.evaluate(agent_task)
    passed = sum(
        all(assertion.value for assertion in case.assertions.values())
        for case in report.cases
    )
    print(f'Pass rate: {passed / len(report.cases):.0%}')
    print(f'Total cases: {len(report.cases)}')

asyncio.run(main())
