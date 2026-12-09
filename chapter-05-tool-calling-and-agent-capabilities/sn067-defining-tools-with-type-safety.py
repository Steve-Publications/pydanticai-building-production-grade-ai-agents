# Chapter 5: Tool Calling and Agent Capabilities
# Section: Defining Tools with Type Safety
# Language: python  |  source.md line 1584
@agent.tool_plain
def convert_currency(amount: float, from_currency: str, to_currency: str) -> float:
    """Convert an amount between currencies.
    
    Args:
        amount: The amount to convert
        from_currency: Source currency code (e.g., 'USD')
        to_currency: Target currency code (e.g., 'EUR')
    """
    rates = {'USD': 1.0, 'EUR': 0.92, 'GBP': 0.79, 'JPY': 149.5}
    return amount * rates[to_currency] / rates[from_currency]
