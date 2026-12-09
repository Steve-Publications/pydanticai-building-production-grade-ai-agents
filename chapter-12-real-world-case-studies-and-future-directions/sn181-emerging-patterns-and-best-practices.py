# Chapter 12: Real-World Case Studies and Future Directions
# Section: Emerging Patterns and Best Practices
# Language: python  |  source.md line 4557
import asyncio

from pydantic_evals import Case, Dataset
from pydantic_evals.evaluators import EqualsExpected

dataset = Dataset(
    name='support-qa',
    cases=[
        Case(name='qa_1', inputs='How do I reset my password?',
             expected_output='You can reset your password...',
             evaluators=[EqualsExpected()]),
        Case(name='qa_2', inputs='What is your return policy?',
             expected_output='We accept returns within 30 days...',
             evaluators=[EqualsExpected()]),
    ],
)

class OrderDB:
    def get_order(self, order_id: str) -> dict:
        # In production, wire in your real order database client
        return {'id': order_id, 'status': 'shipped'}

class KnowledgeBase:
    def search(self, query: str) -> list[dict]:
        return [{'title': 'Help article', 'snippet': '...'}]

async def answer(question: str) -> SupportResponse:
    deps = SupportDeps(db=OrderDB(), kb=KnowledgeBase())
    result = await support_agent.run(question, deps=deps)
    return result.output

async def main():
    results = await dataset.evaluate(answer)
    total = len(results.cases) + len(results.failures)  # failed cases are reported separately
    passed = sum(
        all(assertion.value for assertion in case.assertions.values())
        for case in results.cases
    )
    if total:
        print(f'Pass rate: {passed / total:.0%} ({len(results.failures)} case errors)')
    else:
        print('No cases ran')

asyncio.run(main())
