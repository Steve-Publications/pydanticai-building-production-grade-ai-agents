# Chapter 15: Agent Evaluation and Continuous Improvement
# Section: Semantic Similarity
# Language: python  |  source.md line 5847
import asyncio

from pydantic_evals.evaluators import LLMJudge

# Judge whether each answer conveys the same meaning as the expected answer
support_dataset.add_evaluator(LLMJudge(
    rubric='Does the response convey the same meaning as the expected answer?',
    include_expected_output=True,
    model='openai:gpt-5.6-terra',
))

async def main():
    report = await support_dataset.evaluate(agent_task)
    print('cases evaluated:', len(report.cases))

asyncio.run(main())
