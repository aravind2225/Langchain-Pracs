import os
import streamlit as st
# from dotenv import load_dotenv
from langchain_community.chat_models import ChatOllama

# load_dotenv()

# OPENAI_API_KEY = os.environ.get('OPEN_AI_API_KEY')

llm = ChatOllama(model='gemma:2b')

st.title("Hey Whatsup, Ask me something")

question=st.text_input("Please Enter your Query")

if question:
    response=llm.invoke(question)
    st.write(response.content)