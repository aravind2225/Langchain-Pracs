import os
import streamlit as st
from dotenv import load_dotenv

# LangChain
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

#Embeddings
from langchain_huggingface.embeddings import HuggingFaceEmbeddings

#LLM
from langchain_groq import ChatGroq

# Vector DB
from langchain_chroma import Chroma

# BM25
from rank_bm25 import BM25Okapi


# -----------------------------
# Streamlit UI Config
# -----------------------------
st.set_page_config(page_title="Vitamins RAG Assistant", layout="wide")

st.title("🥗 Vitamin RAG Q&A Assistant")

# -----------------------------
# Cache Heavy Objects
# -----------------------------
@st.cache_resource
def load_rag_system():
    # Load document
    loader = TextLoader("vitamin_guide.txt", encoding="utf-8")
    documents = loader.load()

    # Chunking
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )
    docs = text_splitter.split_documents(documents)

    # Embeddings
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Chroma
    vectorstore = Chroma.from_documents(docs, embeddings)

    # BM25
    texts = [doc.page_content for doc in docs]
    tokenized_texts = [text.split() for text in texts]
    bm25 = BM25Okapi(tokenized_texts)

    return docs, vectorstore, bm25

docs, vectorstore, bm25 = load_rag_system()

# -----------------------------
# LLM
# -----------------------------
load_dotenv()
groq_api_key = os.environ.get('GROQ_API_KEY')
llm = ChatGroq(
    model_name="llama-3.1-8b-instant",
    temperature=0.3,
    api_key=groq_api_key
)

# -----------------------------
# Hybrid Retriever
# -----------------------------
def hybrid_retriever(query, k=4):
    # Vector search
    vector_docs = vectorstore.similarity_search(query, k=k)

    # BM25 search
    tokenized_query = query.split()
    bm25_scores = bm25.get_scores(tokenized_query)

    bm25_top_indices = sorted(
        range(len(bm25_scores)),
        key=lambda i: bm25_scores[i],
        reverse=True
    )[:k]

    bm25_docs = [docs[i] for i in bm25_top_indices]

    # Merge
    combined = {doc.page_content: doc for doc in vector_docs}
    for doc in bm25_docs:
        combined[doc.page_content] = doc

    return list(combined.values())[:k]

# -----------------------------
# Answer Generator
# -----------------------------
def generate_answer(query, chat_history):
    retrieved_docs = hybrid_retriever(query)

    context = "\n\n".join([doc.page_content for doc in retrieved_docs])

    # Add history awareness
    history_text = "\n".join(
        [f"User: {q}\nAssistant: {a}" for q, a in chat_history]
    )

    prompt = f"""
            You are a nutrition expert assistant.

            Conversation History:
            {history_text}

            Use ONLY the context below to answer the question.
            If answer is not present, say "I don't know based on the document."

            Context:
            {context}

            Question:
            {query}
            """

    response = llm.invoke(prompt)
    return response.content if hasattr(response, "content") else str(response), retrieved_docs

# -----------------------------
# Groundedness Check
# -----------------------------
# def groundedness_check(answer, docs):
#     context = " ".join([doc.page_content for doc in docs])

#     if answer.lower() in context.lower():
#         return "✅ Highly Grounded"
#     else:
#         return "⚠️ Partially Grounded (Verify)"


# -----------------------------
# Session State (History)
# -----------------------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# -----------------------------
# Chat UI
# -----------------------------
query = st.chat_input("Ask about vitamins...")

if query:
    answer, retrieved_docs = generate_answer(query, st.session_state.chat_history)

    # grounding = groundedness_check(answer, retrieved_docs)

    # Save history
    st.session_state.chat_history.append((query, answer))

# -----------------------------
# Display Chat
# -----------------------------
for q, a in st.session_state.chat_history:
    with st.chat_message("user"):
        st.write(q)

    with st.chat_message("assistant"):
        st.write(a)

# -----------------------------
# Groundedness Display
# -----------------------------
# if query:
#     st.markdown(f"**Groundedness:** {grounding}")

# -----------------------------
# Debug: Show Retrieved Chunks
# -----------------------------
with st.expander("🔍 Retrieved Context (Debug)"):
    if query:
        for i, doc in enumerate(retrieved_docs):
            st.write(f"Chunk {i+1}:")
            st.write(doc.page_content)
            st.write("---")