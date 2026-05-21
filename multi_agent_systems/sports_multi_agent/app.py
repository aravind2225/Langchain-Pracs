import streamlit as st

from graph.builder import build_graph

graph = build_graph()

st.set_page_config(
    page_title="Cricket Multi-Agent Research System",
    layout="wide"
)

st.title("🏏 Cricket Multi-Agent Research System")

st.markdown(
    """
This AI system performs:

- Cricket Research
- Match Analysis
- Team Insights
- Player Analysis
- Final Report Generation
"""
)

# =========================
# USER QUERY
# =========================

query = st.text_area(
    "Enter Cricket Research Query"
)

# =========================
# DISPLAY GRAPH ONLY ONCE
# =========================

if query:

    st.subheader("Workflow Graph")

    st.image(
        "workflow_graph.png",
        use_container_width=True
    )

    with open("workflow_graph.png", "rb") as file:

        st.download_button(
            label="Download Workflow Graph",
            data=file,
            file_name="workflow_graph.png",
            mime="image/png"
        )

# =========================
# RUN WORKFLOW
# =========================

if st.button("Run Multi-Agent System"):

    if query:

        with st.spinner("Running AI Agents..."):

            initial_state = {
                "user_query": query,
                "research_findings": [],
                "analysis": "",
                "verified_facts": [],
                "final_report": "",
                "next_agent": ""
            }

            result = graph.invoke(initial_state)

        st.success("Workflow Completed")

        # =========================
        # RESEARCH FINDINGS
        # =========================

        st.subheader("Research Findings")

        for item in result["research_findings"]:
            st.write(item)

        # =========================
        # ANALYSIS
        # =========================

        st.subheader("Analysis")

        st.write(result["analysis"])

        # =========================
        # VERIFIED FACTS
        # =========================

        st.subheader("Verified Facts")

        for fact in result["verified_facts"]:
            st.write(fact)

        # =========================
        # FINAL REPORT
        # =========================

        st.subheader("Final Report")

        st.write(result["final_report"])