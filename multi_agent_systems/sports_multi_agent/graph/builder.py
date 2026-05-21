from langgraph.graph import StateGraph, END

from graph.state import GraphState

from agents.supervisor import supervisor_agent
from agents.research_agent import research_agent
from agents.analysis_agent import analysis_agent
from agents.fact_checker import fact_checker_agent
from agents.report_agent import report_agent

from graph.routing import route_supervisor


def build_graph():

    workflow = StateGraph(GraphState)

    workflow.add_node("supervisor", supervisor_agent)

    workflow.add_node("research", research_agent)

    workflow.add_node("analysis", analysis_agent)

    workflow.add_node("factcheck", fact_checker_agent)

    workflow.add_node("report", report_agent)

    workflow.set_entry_point("supervisor")

    workflow.add_conditional_edges(
        "supervisor",
        route_supervisor,
        {
            "research": "research",
            "analysis": "analysis"
        }
    )

    workflow.add_edge("research", "analysis")

    workflow.add_edge("analysis", "factcheck")

    workflow.add_edge("factcheck", "report")

    workflow.add_edge("report", END)

    compiled_graph = workflow.compile()

    # SAVE GRAPH IMAGE
    png_graph = compiled_graph.get_graph().draw_mermaid_png()

    with open("workflow_graph.png", "wb") as f:
        f.write(png_graph)

    return compiled_graph