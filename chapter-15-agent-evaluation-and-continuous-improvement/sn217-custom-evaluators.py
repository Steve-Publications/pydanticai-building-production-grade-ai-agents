# Chapter 15: Agent Evaluation and Continuous Improvement
# Section: Custom Evaluators
# Language: python  |  source.md line 5907
import asyncio

from pydantic_evals.evaluators import Evaluator, EvaluatorContext

class ToneEvaluator(Evaluator):
    """Checks if the agent's response has a professional, helpful tone."""

    def evaluate(self, ctx: EvaluatorContext) -> bool:
        negative_phrases = ['idk', 'i dont know', 'not sure', 'no idea', 'shrug']
        return not any(phrase in ctx.output.lower() for phrase in negative_phrases)

support_dataset.add_evaluator(ToneEvaluator())

async def main():
    report = await support_dataset.evaluate(agent_task)
    passed = sum(
        all(assertion.value for assertion in case.assertions.values())
        for case in report.cases
    )
    print(f'Tone pass rate: {passed / len(report.cases):.0%}')

asyncio.run(main())
