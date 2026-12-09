# Chapter 15: Agent Evaluation and Continuous Improvement
# Section: Model Comparison
# Language: python  |  source.md line 5995
import asyncio

from pydantic_evals.evaluators import EqualsExpected

async def compare_models():
    models = [
        'openai:gpt-5.6-terra',
        'anthropic:claude-sonnet-5',
        'google:gemini-3.8-flash',
    ]

    for model_name in models:
        agent = Agent(model_name, instructions='You are a helpful assistant.')

        async def task(question: str) -> str:
            result = await agent.run(question)
            return result.output

        report = await support_dataset.evaluate(task)
        passed = sum(
            all(assertion.value for assertion in case.assertions.values())
            for case in report.cases
        )
        rate = passed / len(report.cases)
        print(f'{model_name}: pass rate {rate:.0%}')

asyncio.run(compare_models())
