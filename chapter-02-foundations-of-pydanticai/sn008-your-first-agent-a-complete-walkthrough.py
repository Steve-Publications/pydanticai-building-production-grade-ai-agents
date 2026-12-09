# Chapter 2: Foundations of PydanticAI
# Section: Your First Agent: A Complete Walkthrough
# Language: python  |  source.md line 233
# All messages in the conversation, including system prompts and tool exchanges
all_messages = result.all_messages()

# Only the new messages generated during this particular run
new_messages = result.new_messages()

# Use these for continuation: pass message_history to subsequent runs.
# Fresh agent: the previous agent's model client is bound to a closed event loop
# (asyncio.run() resets the current loop), but the conversation travels with
# message_history, so a new agent continues it seamlessly.
result2 = Agent('openai:gpt-5.6-terra').run_sync('What about Spain?', message_history=new_messages)
