# Chapter 11: Deployment, Monitoring and Production Patterns
# Section: CI/CD Pipelines for AI Applications
# Language: python  |  source.md line 4228
import asyncio

from pydantic_ai import Agent
from pydantic_evals import Case, Dataset
from pydantic_evals.evaluators import EqualsExpected

dataset = Dataset(
    name='support-eval',
    cases=[
        Case(name='test_1', inputs='Question 1', expected_output='Answer 1',
             evaluators=[EqualsExpected()]),
        Case(name='test_2', inputs='Question 2', expected_output='Answer 2',
             evaluators=[EqualsExpected()]),
    ],
)

agent = Agent('openai:gpt-5.6-terra')

async def answer_question(question: str) -> str:
    result = await agent.run(question)
    return result.output

async def main():
    results = await dataset.evaluate(answer_question)
    total = len(results.cases) + len(results.failures)  # failed cases are reported separately
    passed = sum(
        all(assertion.value for assertion in case.assertions.values())
        for case in results.cases
    )
    if total:
        print(f'Success rate: {passed / total:.0%} ({len(results.failures)} case errors)')
    else:
        print('No cases ran')

asyncio.run(main())
