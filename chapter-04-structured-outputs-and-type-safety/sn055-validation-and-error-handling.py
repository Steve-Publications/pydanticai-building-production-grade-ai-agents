# Chapter 4: Structured Outputs and Type Safety
# Section: Validation and Error Handling
# Language: python  |  source.md line 1236
@agent.output_validator
def production_validator(ctx: RunContext[object], data: Person) -> Person:
    if ctx.validation_context.get('environment') == 'production':
        # Stricter validation in production
        if len(data.name) < 2:
            raise ModelRetry('Name too short for production')
    return data
