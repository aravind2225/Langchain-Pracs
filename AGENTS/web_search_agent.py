from dotenv import load_dotenv
import os
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_groq import ChatGroq
from tavily import TavilyClient

load_dotenv()
tavily_api_key=os.environ.get('TAVILY_API_KEY')
tavily=TavilyClient(api_key=tavily_api_key)

@tool
def search(query):
    """
    Tool that searches over the internet

    args:
    Search query need to queried over the internet
    Result:
    The Response for the query.
    """
    print("Searching: ", query)
    return tavily.search(query=query)

groq_api_key = os.environ.get('GROQ_API_KEY')
llm = ChatGroq(
    model="qwen/qwen3-32b",
    temperature=0,
    api_key=groq_api_key
)

tools = [search]
agent=create_agent(
    model=llm,
    tools=tools
)

def main():
    print("Agent is Up and Running::")
    result=agent.invoke({"messages":HumanMessage(content="Please Search for 3 Data Scientist jobs in India")})
    print(result)

if __name__=="__main__":
    main()