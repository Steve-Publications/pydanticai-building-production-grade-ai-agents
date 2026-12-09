# Chapter 15: Agent Evaluation and Continuous Improvement
# Section: LLM-as-Judge
# Language: python  |  source.md line 5870
import asyncio

from pydantic_evals.evaluators import LLMJudge

# The rubric plays the role of the judge's instructions; pydantic-evals runs
# the judge model for every case and records the verdict as an assertion.
support_dataset.add_evaluator(LLMJudge(
    rubric=(
        'You are an impartial judge evaluating customer support responses. '
        'Rate each response on a scale of 1-5 based on: '
        '- Accuracy of information '
        '- Completeness (did it answer the question fully?) '
        '- Tone (is it professional and helpful?) '
        '- Clarity (is it easy to understand?) '
        'Does this response score 4 or higher?'
    ),
    include_input=True,
    include_expected_output=True,
    model='openai:gpt-5.6-terra',
))

async def main():
    report = await support_dataset.evaluate(agent_task)
    passed = sum(
        all(assertion.value for assertion in case.assertions.values())
        for case in report.cases
    )
    print(f'Judge pass rate: {passed / len(report.cases):.0%}')

asyncio.run(main())
