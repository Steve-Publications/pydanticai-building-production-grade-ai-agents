# Chapter 7: Workflows and Multi-Agent Systems
# Section: Graph-Based Control Flow
# Language: python  |  source.md line 2629
@g.step
async def triage_step(ctx: StepContext[ResearchState, None, str]) -> str:
    """Decide whether to escalate based on research urgency."""
    # Check if the research indicates an urgent issue
    if 'urgent' in ctx.state.research_summary.lower() or 'critical' in ctx.state.research_summary.lower():
        # Return a special value to trigger escalation path
        return 'ESCALATE'
    # Normal path: pass research to analysis
    return ctx.state.research_summary

# Define branches: escalation goes directly to end, normal goes to analysis
escalation = g.decision()
escalation = escalation.branch(
    # Urgent: skip analysis
    g.match(str, matches=lambda value: value == 'ESCALATE').to(g.end_node),
)
escalation = escalation.branch(
    # Normal flow: pass the research through to analysis
    g.match(str).to(analysis_step),
)
g.add(
    # Route research through triage instead of straight to analysis
    g.edge_from(research_step).to(triage_step),
    g.edge_from(triage_step).to(escalation),
    # Every path must reach the end node: build() validates this and raises
    # GraphValidationError if any step has no outgoing edge
    g.edge_from(analysis_step).to(g.end_node),
)
