# Chapter 15: Agent Evaluation and Continuous Improvement
# Section: Logfire Integration for Evaluation Reports
# Language: python  |  source.md line 6200
import asyncio

import logfire

# Configure Logfire; every agent run inside the evaluation is traced
logfire.configure()
logfire.instrument_pydantic_ai()

# Run evaluation; traces appear in the Logfire dashboard
async def main():
    report = await support_dataset.evaluate(agent_task)
    print('cases evaluated:', len(report.cases))

asyncio.run(main())
