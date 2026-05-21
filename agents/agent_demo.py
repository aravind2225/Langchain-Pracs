import streamlit as st
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langchain_community.agent_toolkits.load_tools import load_tools
from langchain_core.globals import set_debug

set_debug(True)

load_dotenv()
# groq_api_key = os.environ.get("GROQ_API_KEY")
# ------------------------------
# 1. LLM setup
# ------------------------------
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0,
    api_key=os.getenv("GROQ_API_KEY")
)


# ------------------------------
# 2. Tools (Wikipedia + DuckDuckGo)
# ------------------------------
tools = load_tools(['wikipedia','ddg-search'])


# ------------------------------
# 3. ReAct-style system prompt
# ------------------------------
react_system_prompt = """
You are a ReAct-style AI agent.

Follow this loop carefully:
1. THOUGHT: Think step by step about what to do next.
2. ACTION: When needed, call one of the tools (wikipedia, ddg-search).
3. OBSERVATION: Read the tool result and decide the next step.

Repeat THOUGHT → ACTION → OBSERVATION
until you are ready to give the final answer.

When you are confident, stop using tools and respond with a clear, concise final answer to the user.
"""


# ------------------------------
# 4. Create Agent (new v1 API)
# ------------------------------

#TODO: Create Agent
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=react_system_prompt
)
# ------------------------------
# 5. Streamlit UI
# ------------------------------
st.title("AI Agent (ReAct style – LangChain v1)")

task = st.text_input("Assign me a task")

if task:
    result = agent.invoke(
        {
            "messages": [{"role":"user","content":task}]
        }
    )
    final_msg=result['messages'][-1]
    st.write(final_msg.content)