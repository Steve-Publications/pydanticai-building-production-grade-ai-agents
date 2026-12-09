# Chapter 12: Real-World Case Studies and Future Directions
# Section: Emerging Patterns and Best Practices
# Language: python  |  source.md line 4651
import asyncio

async def evaluate_production():
    while True:
        samples = await get_recent_production_samples()
        results = await dataset.evaluate(answer)
        passed = sum(
            all(assertion.value for assertion in case.assertions.values())
            for case in results.cases
        )
        pass_rate = passed / len(results.cases)
        if pass_rate < 0.9:
            send_alert(f'Agent performance degraded: {pass_rate:.0%}')
        await asyncio.sleep(3600)  # Check every hour
