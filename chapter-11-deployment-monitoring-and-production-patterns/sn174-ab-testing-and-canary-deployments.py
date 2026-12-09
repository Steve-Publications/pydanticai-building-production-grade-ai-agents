# Chapter 11: Deployment, Monitoring and Production Patterns
# Section: A/B Testing and Canary Deployments
# Language: python  |  source.md line 4287
async def ab_test_agent(user_id: str, message: str):
    variant = get_user_variant(user_id)
    
    if variant == 'A':
        # Current configuration
        result = await stable_agent.run(message, deps=deps)
    elif variant == 'B':
        # New model or prompt
        result = await new_agent.run(message, deps=deps)
    else:
        result = await fallback_agent.run(message, deps=deps)
    
    logfire.info('A/B test', variant=variant, user_id=user_id)
    return result.output
