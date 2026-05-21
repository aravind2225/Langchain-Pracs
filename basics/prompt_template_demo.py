import os
import streamlit as st
# from dotenv import load_dotenv
from langchain_community.chat_models import ChatOllama
from langchain_core.prompts import PromptTemplate


llm = ChatOllama(model='gemma:2b')

prompt_template =PromptTemplate(
    input_variables=['country','n_paras','language'],
    template="""
        You are are an expect in traditional cuisines. You provide information for 
        specific dish from a specific country.
        Avoid giving information about fictional places, If the country is invalid 
        or does not exit: answer I dont know.

        Answer the question : What is the traditional cuisine of {country}?
        Answer in {n_paras} shprtly in {language}
"""
)


st.title("Cuisine app")

country=st.text_input("Please Enter the country")
paras=st.number_input("Answer in how many paras ?")
lang=st.text_input("answer in which language ?")

if country:
    response=llm.invoke(prompt_template.format(country=country,
                                               n_paras=paras,
                                               language=lang))
    st.write(response.content)