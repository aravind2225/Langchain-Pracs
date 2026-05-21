import os
# from dotenv import load_dotenv
from langchain_community.chat_models import ChatOllama

# load_dotenv()

# OPENAI_API_KEY = os.environ.get('OPEN_AI_API_KEY')

llm = ChatOllama(model='gemma:2b')

question=input("Please Enter your Query")

response=llm.invoke(question)
print(response.content)