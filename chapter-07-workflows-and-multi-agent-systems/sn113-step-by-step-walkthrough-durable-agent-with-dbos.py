# Chapter 7: Workflows and Multi-Agent Systems
# Section: Step-by-Step Walkthrough: Durable Agent with DBOS
# Language: python  |  source.md line 2781
import asyncio

from dbos import DBOS

# Resume a previously interrupted workflow
async def main():
    workflow_id = 'some-workflow-id'
    handle = await DBOS.resume_workflow_async(workflow_id)
    result = await handle.get_result()
    print(result)

asyncio.run(main())
