from graph.state import GraphState

from tools.tavily_search import search_web


def research_agent(state: GraphState):

    query = state["user_query"]

    findings = search_web(query)

    state["research_findings"] = findings

    return state