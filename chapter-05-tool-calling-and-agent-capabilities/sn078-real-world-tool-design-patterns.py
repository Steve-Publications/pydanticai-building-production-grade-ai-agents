# Chapter 5: Tool Calling and Agent Capabilities
# Section: Real-World Tool Design Patterns
# Language: python  |  source.md line 1808
from pydantic_ai import DeferredToolResults, ToolApproved

run = agent.run_sync('Transfer 50 dollars to account #42.')
if isinstance(run.output, DeferredToolRequests):
    results = DeferredToolResults()
    for call in run.output.approvals:
        results.approvals[call.tool_call_id] = ToolApproved(override_args=call.args)

    resumed = agent.run_sync(
        'Continue the transfer.',
        deferred_tool_results=results,
        message_history=run.all_messages(),
    )
    print(resumed.output)
