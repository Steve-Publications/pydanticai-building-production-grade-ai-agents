# Chapter 7: Workflows and Multi-Agent Systems
# Section: Step-by-Step Walkthrough: Durable Agent with DBOS
# Language: python  |  source.md line 2744
from dbos import DBOS

DBOS(config={
    'name': 'pydantic-ai-demo',
    'system_database_url': 'postgresql://postgres:postgres@localhost:5432/pydantic_ai_db',
})
DBOS.launch()

@DBOS.workflow()
async def research_workflow(topic: str) -> str:
    deps = ResearchDeps(api_key='your-key')
    result = await durable_agent.run(topic, deps=deps)
    return result.output

async def main():
    handle = await DBOS.start_workflow_async(
        research_workflow, 'Research the latest developments in quantum computing.'
    )
    print(await handle.get_result())

import asyncio
asyncio.run(main())
