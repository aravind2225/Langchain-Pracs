import os
import streamlit as st
from langchain_community.chat_models import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOllama(model='mistral')

title_template = ChatPromptTemplate.from_messages(
    [
        ("system","You are a agile coach, Answer any questions related to agile"),
        ("human","{input}")
    ]
)

st.title("Agile Guide")

input=st.text_input("Query here please")
chain = title_template | llm

if input:
    response=chain.invoke({"input":input})
    st.write(response.content)