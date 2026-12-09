# Chapter 15: Agent Evaluation and Continuous Improvement
# Section: Structured Output Evaluation
# Language: python  |  source.md line 6029
import asyncio

from pydantic import BaseModel
from pydantic_ai import Agent
from pydantic_evals import Dataset, Case
from pydantic_evals.evaluators import Evaluator, EvaluatorContext

class SupportAnswer(BaseModel):
    response: str
    category: str
    confidence: float

class CategoryAccuracyEvaluator(Evaluator):
    """Checks if the agent's category classification is correct."""

    def __init__(self):
        self.expected_categories = {
            'password-reset': 'account',
            'return-policy': 'policies',
            'shipping-times': 'shipping',
            'billing-issue': 'billing',
            'feature-request': 'features',
        }

    def evaluate(self, ctx: EvaluatorContext) -> bool:
        expected = self.expected_categories.get(ctx.name)
        return ctx.output.category == expected if expected else True

structured_dataset = Dataset(
    name='structured-support-eval',
    cases=[
        Case(name='password-reset', inputs='How do I reset my password?', metadata={'category': 'account'}),
        Case(name='return-policy', inputs='What is your return policy?', metadata={'category': 'policies'}),
        Case(name='shipping-times', inputs='How long does shipping take?', metadata={'category': 'shipping'}),
        Case(name='billing-issue', inputs='I was charged twice for order #12345', metadata={'category': 'billing'}),
        Case(name='feature-request', inputs='Do you plan to add dark mode?', metadata={'category': 'features'}),
    ],
)

structured_agent = Agent(
    'openai:gpt-5.6-terra',
    output_type=SupportAnswer,
    instructions='Classify and answer support queries.',
)

structured_dataset.add_evaluator(CategoryAccuracyEvaluator())

async def structured_task(question: str) -> SupportAnswer:
    result = await structured_agent.run(question)
    return result.output

async def main():
    report = await structured_dataset.evaluate(structured_task)
    passed = sum(
        all(assertion.value for assertion in case.assertions.values())
        for case in report.cases
    )
    print(f'Category accuracy: {passed / len(report.cases):.0%}')

asyncio.run(main())
