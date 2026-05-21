import os
import streamlit as st
from langchain_community.chat_models import ChatOllama
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_community.chat_message_histories.in_memory import ChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

llm = ChatOllama(model='mistral')

title_template = ChatPromptTemplate.from_messages(
    [
        ("system","You are a agile coach, Answer any questions related to agile"),
        MessagesPlaceholder(variable_name='chat_history'),
        ("human","{input}")
    ]
)

chain = title_template | llm

history_for_chain = ChatMessageHistory()

chain_with_history = RunnableWithMessageHistory(
    chain,
    lambda seesion_id : history_for_chain,
    input_messages_key='input',
    history_messages_key= 'chat_history'

)


print("Agile Guide")


while True:
    input=input("Query here please")
    if input:
        response=chain_with_history.invoke({"input":input},
                                        config={"configurable":{"session_id":"abc123"}})
        print(response.content)