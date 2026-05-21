from graph.state import GraphState


def supervisor_agent(state: GraphState):

    query = state["user_query"]

    query = query.lower()

    if "research" in query:
        next_agent = "research"

    elif "analyze" in query:
        next_agent = "analysis"

    else:
        next_agent = "research"

    state["next_agent"] = next_agent

    return state