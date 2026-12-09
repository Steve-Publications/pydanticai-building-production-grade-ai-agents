# Chapter 16: Real-Time Voice Conversations with PydanticAI
# Section: Step-by-Step Walkthrough: Building a Production Voice Agent
# Language: python  |  source.md line 6415
import asyncio

class OrderDatabase:
    ...  # your order database client

class ProductKnowledgeBase:
    ...  # your product information source

async def handle_voice_call(customer_id: str | None = None):
    deps = VoiceAgentDeps(
        customer_id=customer_id,
        order_db=OrderDatabase(),
        product_knowledge=ProductKnowledgeBase(),
    )

    async with agent.realtime('openai:gpt-realtime', deps=deps).session() as session:
        print(f'Starting voice session for customer {customer_id}')
        # Session stays open until close() is called or connection drops
        await asyncio.Event().wait()
        print('Session ended.')
