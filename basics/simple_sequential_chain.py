import os
import streamlit as st
# from dotenv import load_dotenv
from langchain_community.chat_models import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm = ChatOllama(model='mistral')

title_template = PromptTemplate(
    input_variables=['topic'],
    template="""
       You are an experienced speech writer.
        You need to craft an impactful title for a speech
        on the following topic: {topic}
        Answer exactly with one title. 
"""
)

speech_template = PromptTemplate(
    input_variables=['title'],
    template="""
       You need to write a powerful speech of 350 words
        for the following title: {title}
"""
)

title_chain = title_template | llm | StrOutputParser() | (lambda title : (st.write(title),title)[1])
speech_chain = speech_template | llm 

final_chain = title_chain | speech_chain

st.title("Speech Guide")

topic=st.text_input("Topic here please")


if topic:
    response=final_chain.invoke({"topic":topic})
    st.write(response.content)