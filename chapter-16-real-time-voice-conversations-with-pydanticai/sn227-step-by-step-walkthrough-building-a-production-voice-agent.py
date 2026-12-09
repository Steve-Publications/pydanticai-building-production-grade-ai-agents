# Chapter 16: Real-Time Voice Conversations with PydanticAI
# Section: Step-by-Step Walkthrough: Building a Production Voice Agent
# Language: python  |  source.md line 6376
@agent.tool
async def lookup_customer(ctx: RunContext[VoiceAgentDeps], phone_number: str) -> str:
    """Look up a customer by their phone number.

    Args:
        phone_number: The customer's phone number
    """
    # In production, query your CRM
    customer = ctx.deps.customer_db.get_by_phone(phone_number)
    if customer:
        return f'Customer found: {customer.name}, {customer.email}'
    return 'No customer found with that number.'

@agent.tool
async def check_order(ctx: RunContext[VoiceAgentDeps], order_id: str) -> str:
    """Check the status and details of an order.

    Args:
        order_id: The order ID number
    """
    order = ctx.deps.order_db.get(order_id)
    if order:
        return (
            f'Order {order_id}: Status is {order.status}. '
            f'Total was ${order.total:.2f}. '
            f'Shipped to {order.shipping_address}.'
        )
    return f'Order {order_id} not found.'

@agent.tool
async def initiate_refund(ctx: RunContext[VoiceAgentDeps], order_id: str) -> str:
    """Start a refund process for an order."""
    refund = ctx.deps.order_db.initiate_refund(order_id)
    return f'Refund initiated for order {order_id}. Reference: {refund.refund_id}'
