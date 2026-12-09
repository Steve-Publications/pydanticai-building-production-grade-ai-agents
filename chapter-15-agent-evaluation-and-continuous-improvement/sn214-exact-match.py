# Chapter 15: Agent Evaluation and Continuous Improvement
# Section: Exact Match
# Language: python  |  source.md line 5828
import asyncio

from pydantic_evals.evaluators import EqualsExpected

# Score each case by exact comparison with the expected output
support_dataset.add_evaluator(EqualsExpected())

async def main():
    report = await support_dataset.evaluate(agent_task)
    print('cases evaluated:', len(report.cases))

asyncio.run(main())
