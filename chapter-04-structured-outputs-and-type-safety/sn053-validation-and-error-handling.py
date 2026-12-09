# Chapter 4: Structured Outputs and Type Safety
# Section: Validation and Error Handling
# Language: python  |  source.md line 1210
@agent.output_validator
async def validate_suitability(ctx: RunContext[object], data: Person) -> Person:
    if ctx.partial_output:  # streamed runs validate partial output too; only check the final one
        return data
    if data.age < 18:
        raise ModelRetry('Must be at least 18 years old')
    if not await email_deliverable(data.email):  # async checks are supported
        raise ModelRetry(f'Email domain {data.email.split("@")[-1]} does not accept mail')
    return data
