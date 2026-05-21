import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

OPENAI_API_KEY = os.environ.get('OPEN_AI_API_KEY')

llm = ChatOpenAI(model='gpt-4o',api_key=OPENAI_API_KEY)

question=input("Please Enter your Query")

response=llm.invoke(question)
print(response.content)