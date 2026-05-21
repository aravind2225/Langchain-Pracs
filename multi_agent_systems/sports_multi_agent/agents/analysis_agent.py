from graph.state import GraphState

from utils.llm import llm


def analysis_agent(state: GraphState):

    findings = state["research_findings"]

    prompt = f"""
You are a professional cricket analyst.

Analyze the following cricket research findings.

Provide:
1. Key Insights
2. Team Analysis
3. Player Performance Insights
4. Match Trends
5. Strategic Observations

Research Findings:
{findings}
"""

    response = llm.invoke(prompt)

    state["analysis"] = response.content

    return state