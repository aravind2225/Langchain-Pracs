from typing import TypedDict, List, Dict


class GraphState(TypedDict):

    user_query: str

    research_findings: List[str]

    analysis: str

    verified_facts: List[str]

    final_report: str

    next_agent: str