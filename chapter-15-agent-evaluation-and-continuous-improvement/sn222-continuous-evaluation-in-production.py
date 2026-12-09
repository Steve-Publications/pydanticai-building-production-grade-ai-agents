# Chapter 15: Agent Evaluation and Continuous Improvement
# Section: Continuous Evaluation in Production
# Language: python  |  source.md line 6148
from pydantic_evals import Dataset, Case
from datetime import datetime, timedelta

async def get_production_sample(start_date: datetime, end_date: datetime, limit: int = 100) -> Dataset:
    """Sample recent production interactions for evaluation."""
    # In production, fetch from your database or analytics system
    interactions = await fetch_production_interactions(start_date, end_date, limit)

    cases = [
        Case(
            name=f'prod_{interaction["id"]}',
            inputs=interaction['user_message'],
            expected_output=interaction['human_approved_response'],  # Requires human review
            metadata={
                'timestamp': interaction['timestamp'],
                'user_segment': interaction.get('user_segment', 'unknown'),
            },
        )
        for interaction in interactions
        if interaction.get('human_approved_response')
    ]

    return Dataset(name=f'production-sample-{start_date.date()}', cases=cases)

async def weekly_production_eval():
    """Run weekly evaluation on production data."""
    end = datetime.now()
    start = end - timedelta(weeks=1)

    dataset = await get_production_sample(start, end)
    if not dataset.cases:
        print('No production samples available')
        return

    report = await dataset.evaluate(agent_task)
    passed = sum(
        all(assertion.value for assertion in case.assertions.values())
        for case in report.cases
    )
    pass_rate = passed / len(report.cases)
    print(f'Weekly production eval: pass rate {pass_rate:.0%}')

    # Alert if quality drops
    if pass_rate < 0.9:
        send_alert(f'Agent quality degraded in production: {pass_rate:.0%}')
