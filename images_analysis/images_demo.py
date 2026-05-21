from langchain_core.prompts import ChatPromptTemplate
from langchain_community.chat_models import ChatOllama
import base64
import streamlit as st

def encode_image(image_path):
    return base64.b64encode(image_path.read()).decode()


llm = ChatOllama(model="qwen2.5vl")
# image = encode_image("")
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant that can describe images."),
        (
            "human",
            [
                {"type": "text", "text": "{input}"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,""{image}",
                        "detail": "low",
                    },
                },
            ],
        ),
    ]
)


chain = prompt | llm

uploaded = st.file_uploader("Upload your image",type=['jpeg','jpg','png'])
question = st.text_input("Enter the question")

if question:
    image=encode_image(uploaded)
    response = chain.invoke({"input":question,"image":image})
    st.write(response.content)