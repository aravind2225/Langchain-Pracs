from graph.state import GraphState

from utils.llm import llm


def fact_checker_agent(state: GraphState):

    findings = state["research_findings"]

    analysis = state["analysis"]

    prompt = f"""
You are a cricket fact-checking AI.

Verify the following research and analysis.

Identify:
- incorrect claims
- misleading information
- unsupported assumptions

Return verified bullet points.

Research:
{findings}

Analysis:
{analysis}
"""

    response = llm.invoke(prompt)

    state["verified_facts"] = [response.content]

    return state