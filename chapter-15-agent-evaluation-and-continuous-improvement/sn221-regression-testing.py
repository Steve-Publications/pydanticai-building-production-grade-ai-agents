# Chapter 15: Agent Evaluation and Continuous Improvement
# Section: Regression Testing
# Language: python  |  source.md line 6096
# tests/test_agent_quality.py
import pytest

from pydantic_ai import Agent
from pydantic_ai.models.test import TestModel
from pydantic_evals import Dataset, Case
from pydantic_evals.evaluators import EqualsExpected

@pytest.fixture
def agent():
    # Deterministic agent under test: TestModel answers without API calls
    a = Agent('openai:gpt-5.6-terra')
    with a.override(model=TestModel()):
        yield a

@pytest.fixture
def regression_dataset():
    return Dataset(
        name='regression-tests',
        cases=[
            Case(name='test_1', inputs='How do I reset my password?',
                 expected_output='Use the Forgot Password link.'),
            Case(name='test_2', inputs='What is the return policy?',
                 expected_output='Returns within 30 days.'),
            # Add critical cases that must not regress
        ],
    )

async def test_agent_pass_rate(agent, regression_dataset):
    """Ensure the agent maintains acceptable quality."""
    regression_dataset.add_evaluator(EqualsExpected())

    async def task(question: str) -> str:
        result = await agent.run(question)
        return result.output

    report = await regression_dataset.evaluate(task)
    passed = sum(
        all(assertion.value for assertion in case.assertions.values())
        for case in report.cases
    )
    rate = passed / len(report.cases)
    assert rate >= 0.9, f'Pass rate {rate:.0%} below 90% threshold'
