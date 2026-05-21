import os
import streamlit as st
# from dotenv import load_dotenv
from langchain_community.chat_models import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser

llm = ChatOllama(model='mistral')

product_template = PromptTemplate(
    input_variables=['product_name','features'],
    template="""
    You are an experienced marketing specialist.
    Create a catchy subject line for a marketing
    email promoting the following product: {product_name}.
    Highlight these features: {features}.
    Respond with only the subject line.
"""
)

email_template = PromptTemplate(
    input_variables=['subject_line','product_name','target_audience'],
    template="""
    You need to write a powerful speech of 350 words
    Write a marketing email of 300 words for the
    product: {product_name}. Use the subject line:
    {subject_line}. Tailor the message for the
    following target audience: {target_audience}.
    Format the output as a JSON object with three
    keys: 'subject', 'audience', 'email' and fill
    them with respective values.
"""
)

product_chain = product_template | llm | StrOutputParser()
email_chain = email_template | llm | JsonOutputParser()

final_chain = (
    product_chain |
    (lambda subject_line : {"subject_line":subject_line,"product_name":pname,"target_audience":target_auds}) |
    email_chain
      )

st.title("Marketing Email Generator")

pname=st.text_input("Name of the product here")
features=st.text_area("Enter features here please")
target_auds=st.text_input("Target audience here please")

if pname:
    response=final_chain.invoke({"product_name":pname,
                                 "features":features,
                                 "target_audience":target_auds})
    st.write(response)