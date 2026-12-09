# Chapter 15: Agent Evaluation and Continuous Improvement
# Section: A/B Testing Prompts and Models
# Language: python  |  source.md line 5936
import asyncio

from pydantic_ai import Agent
from pydantic_evals.evaluators import LLMJudge

# Two different prompt variants
agent_v1 = Agent(
    'openai:gpt-5.6-terra',
    instructions='You are a customer support agent. Be helpful and concise.',
)

agent_v2 = Agent(
    'openai:gpt-5.6-terra',
    instructions=(
        'You are a customer support agent for Acme Corp. Always be polite, '
        'factual and empathetic. Cite your sources when referencing policies. '
        'If you do not know the answer, say so and offer to escalate.'
    ),
)

support_dataset.add_evaluator(LLMJudge(
    rubric='Is this a helpful, accurate and professional response to the question?',
    include_input=True,
    model='openai:gpt-5.6-terra',
))

def make_task(agent):
    async def task(question: str) -> str:
        result = await agent.run(question)
        return result.output
    return task

def pass_rate(report) -> float:
    passed = sum(
        all(assertion.value for assertion in case.assertions.values())
        for case in report.cases
    )
    return passed / len(report.cases)

async def evaluate_and_compare():
    report_v1 = await support_dataset.evaluate(make_task(agent_v1))
    report_v2 = await support_dataset.evaluate(make_task(agent_v2))

    rate_v1 = pass_rate(report_v1)
    rate_v2 = pass_rate(report_v2)
    print(f'v1 pass rate: {rate_v1:.0%}')
    print(f'v2 pass rate: {rate_v2:.0%}')
    print(f'Improvement: {(rate_v2 - rate_v1) * 100:.1f} percentage points')

asyncio.run(evaluate_and_compare())
