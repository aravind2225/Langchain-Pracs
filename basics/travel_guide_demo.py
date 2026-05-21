import os
import streamlit as st
# from dotenv import load_dotenv
from langchain_community.chat_models import ChatOllama
from langchain_core.prompts import PromptTemplate


llm = ChatOllama(model='mistral')

prompt_template =PromptTemplate(
    input_variables=['city','month','language','budget'],
    template="""
       Welcome to the {city} travel guide!
        If you're visiting in {month}, here's what you can do:
        1. Must-visit attractions.
        2. Local cuisine you must try.
        3. Useful phrases in {language}.
        4. Tips for traveling on a {budget} budget.
        Enjoy your trip!
"""
)


st.title("Travel Guide")

city=st.text_input("Please Enter the city")
month=st.text_input("Answer in month")
lang=st.text_input("answer in which language ?")
budget=st.selectbox("Travel Budget",["Low","Medium","High"])

if city and month and lang and budget:
    response=llm.invoke(prompt_template.format(city=city,
                                               month=month,
                                               language=lang,
                                               budget=budget))
    st.write(response.content)