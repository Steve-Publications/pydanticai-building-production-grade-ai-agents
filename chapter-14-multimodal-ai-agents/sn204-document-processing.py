# Chapter 14: Multimodal AI Agents
# Section: Document Processing
# Language: python  |  source.md line 5429
from pydantic import BaseModel, Field
from typing import List, Optional
from pydantic_ai import Agent
from pydantic_ai.messages import DocumentUrl

class InvoiceItem(BaseModel):
    description: str
    quantity: int
    unit_price: float
    total: float

class InvoiceData(BaseModel):
    """Extracted data from an invoice document."""
    vendor_name: str
    invoice_number: str
    date: str
    due_date: Optional[str]
    line_items: List[InvoiceItem]
    subtotal: float
    tax: float
    total_amount: float
    currency: str = 'USD'

invoice_agent = Agent(
    'openai:gpt-5.6-terra',
    output_type=InvoiceData,
    instructions=(
        'Extract all invoice data from the provided document. '
        'Be precise with numbers and dates. If a field is missing, mark it null or empty.'
    ),
)

async def extract_invoice(doc_url: str) -> InvoiceData:
    result = await invoice_agent.run([
        'Extract the complete invoice data from this document.',
        DocumentUrl(url=doc_url),
    ])
    return result.output

import asyncio
asyncio.run(extract_invoice('https://example.com/invoice.pdf'))
