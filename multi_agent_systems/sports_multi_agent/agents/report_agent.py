from graph.state import GraphState

from utils.llm import llm


def report_agent(state: GraphState):

    findings = state["research_findings"]

    analysis = state["analysis"]

    facts = state["verified_facts"]

    prompt = f"""
Generate a professional cricket research report.

Structure:
1. Executive Summary
2. Research Findings
3. Cricket Analysis
4. Verified Facts
5. Final Conclusion

Research Findings:
{findings}

Analysis:
{analysis}

Verified Facts:
{facts}
"""

    response = llm.invoke(prompt)

    state["final_report"] = response.content

    return state