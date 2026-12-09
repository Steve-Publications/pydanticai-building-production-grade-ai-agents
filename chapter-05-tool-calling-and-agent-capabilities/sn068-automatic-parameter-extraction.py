# Chapter 5: Tool Calling and Agent Capabilities
# Section: Automatic Parameter Extraction
# Language: python  |  source.md line 1606
@agent.tool
def search_products(ctx: RunContext[DatabaseConn],
                    category: str,
                    max_price: float | None = None,
                    in_stock: bool = True) -> list[dict]:
    """Search for products matching the given criteria.
    
    Args:
        category: Product category (e.g., 'electronics', 'clothing')
        max_price: Maximum price filter, if any
        in_stock: Whether to include only in-stock items
    """
    # Implementation...
